"""Tests for the client-side `hermes-shellctl` audio daemon.

Loads the extensionless client script by path and exercises the audio
endpoints (`/play`, `/record`, `/ping`) and token auth via Starlette-free
direct handler calls with mocked subprocess/audio helpers. No real audio
devices, mic, or network sockets are touched.
"""
from __future__ import annotations

import importlib.machinery
import importlib.util
import json
from pathlib import Path

import pytest

_CLIENT_PATH = (
    Path(__file__).resolve().parents[2]
    / "hermes_cli" / "shellctl_assets" / "hermes-shellctl"
)


def _load_client():
    loader = importlib.machinery.SourceFileLoader(
        "hermes_shellctl_client", str(_CLIENT_PATH))
    spec = importlib.util.spec_from_loader(loader.name, loader)
    mod = importlib.util.module_from_spec(spec)
    loader.exec_module(mod)
    return mod


client = _load_client()


def test_capabilities_shape():
    caps = client._capabilities()
    # Audio-only slice: play + record keys, no clipboard/open.
    assert set(caps.keys()) == {"play", "record"}
    assert "clipboard" not in caps
    assert "open" not in caps


def test_play_audio_uses_player(monkeypatch, tmp_path):
    calls = {}

    monkeypatch.setattr(client, "_IS_MAC", False)
    monkeypatch.setattr(client, "_which", lambda *c: "/usr/bin/paplay")

    def fake_run(args, **kw):
        calls["args"] = args

    monkeypatch.setattr(client.subprocess, "run", fake_run)
    ok, msg = client._play_audio(str(tmp_path / "a.mp3"))
    assert ok is True
    assert calls["args"][0] == "/usr/bin/paplay"


def test_play_audio_no_player(monkeypatch, tmp_path):
    monkeypatch.setattr(client, "_IS_MAC", False)
    monkeypatch.setattr(client, "_which", lambda *c: None)
    ok, msg = client._play_audio(str(tmp_path / "a.mp3"))
    assert ok is False
    assert "no audio player" in msg


def test_record_mic_reads_wav(monkeypatch, tmp_path):
    monkeypatch.setattr(client, "_IS_MAC", False)
    monkeypatch.setattr(client, "_which", lambda *c: "/usr/bin/arecord")

    def fake_run(args, **kw):
        # Simulate the recorder writing a WAV to the temp path (last arg).
        with open(args[-1], "wb") as f:
            f.write(b"RIFFxxxxWAVEdata")

    monkeypatch.setattr(client.subprocess, "run", fake_run)
    data, msg = client._record_mic(3)
    assert msg == "ok"
    assert data.startswith(b"RIFF")


def test_record_mic_clamps_seconds(monkeypatch, tmp_path):
    seen = {}
    monkeypatch.setattr(client, "_IS_MAC", False)
    monkeypatch.setattr(client, "_which", lambda *c: "/usr/bin/arecord")

    def fake_run(args, **kw):
        seen["dur"] = args[args.index("-d") + 1]
        with open(args[-1], "wb") as f:
            f.write(b"RIFF")

    monkeypatch.setattr(client.subprocess, "run", fake_run)
    client._record_mic(9999)  # over the 120s cap
    assert seen["dur"] == "120"


class _FakeHandler(client._Handler):
    """Bypass BaseHTTPRequestHandler socket setup for direct method tests."""

    def __init__(self, token_hdr="", body=b"", path="/", query=""):
        self._hdrs = {"X-Shellctl-Token": token_hdr,
                      "Content-Length": str(len(body))}
        self._body = body
        self.path = path + (("?" + query) if query else "")
        self.sent = {}

    @property
    def headers(self):
        return self._hdrs

    def send_response(self, code):
        self.sent["code"] = code

    def send_header(self, k, v):
        self.sent.setdefault("headers", {})[k] = v

    def end_headers(self):
        pass

    class _Wfile:
        def __init__(self, outer):
            self.outer = outer

        def write(self, b):
            self.outer.sent["body"] = b

    @property
    def wfile(self):
        return _FakeHandler._Wfile(self)

    class _Rfile:
        def __init__(self, data):
            self.data = data

        def read(self, n):
            return self.data[:n]

    @property
    def rfile(self):
        return _FakeHandler._Rfile(self._body)


def test_ping_is_unauthed(monkeypatch):
    monkeypatch.setattr(client, "_TOKEN", "secret")
    h = _FakeHandler(token_hdr="", path="/ping")
    h.do_GET()
    assert h.sent["code"] == 200
    payload = json.loads(h.sent["body"])
    assert payload["ok"] is True
    assert "caps" in payload


def test_play_requires_auth(monkeypatch):
    monkeypatch.setattr(client, "_TOKEN", "secret")
    h = _FakeHandler(token_hdr="wrong", body=b"x", path="/play")
    h.do_POST()
    assert h.sent["code"] == 401


def test_play_endpoint_dispatches(monkeypatch):
    monkeypatch.setattr(client, "_TOKEN", "secret")
    monkeypatch.setattr(
        client, "_play_audio", lambda p: (True, "played"))
    h = _FakeHandler(token_hdr="secret", body=b"audiodata",
                     path="/play", query="fmt=mp3")
    h.do_POST()
    assert h.sent["code"] == 200
    assert json.loads(h.sent["body"])["ok"] is True


def test_record_endpoint_returns_wav(monkeypatch):
    monkeypatch.setattr(client, "_TOKEN", "secret")
    monkeypatch.setattr(
        client, "_record_mic", lambda s: (b"RIFFwav", "ok"))
    h = _FakeHandler(token_hdr="secret", path="/record", query="secs=4")
    h.do_POST()
    assert h.sent["code"] == 200
    assert h.sent["body"] == b"RIFFwav"


def test_unknown_endpoint_404(monkeypatch):
    monkeypatch.setattr(client, "_TOKEN", "secret")
    h = _FakeHandler(token_hdr="secret", path="/nope")
    h.do_POST()
    assert h.sent["code"] == 404
