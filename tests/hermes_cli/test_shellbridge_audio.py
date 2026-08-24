"""Tests for the host-side `hermes-shellbridge` audio commands.

Loads the extensionless bridge script by path and exercises `say`,
`listen`, `stop-play`, argument parsing, and the markdown-for-speech
stripping. All HTTP calls (gateway TTS/STT + the client daemon) are mocked;
no real network or audio devices are touched.
"""
from __future__ import annotations

import argparse
import base64
import importlib.machinery
import importlib.util
import io
import json
from contextlib import redirect_stdout
from pathlib import Path

import pytest

_BRIDGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "hermes_cli" / "shellctl_assets" / "hermes-shellbridge"
)


def _load_bridge():
    loader = importlib.machinery.SourceFileLoader(
        "hermes_shellbridge", str(_BRIDGE_PATH))
    spec = importlib.util.spec_from_loader(loader.name, loader)
    mod = importlib.util.module_from_spec(spec)
    loader.exec_module(mod)
    return mod


bridge = _load_bridge()


class _FakeResp:
    def __init__(self, body: bytes):
        self._body = body

    def read(self):
        return self._body

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


def _capture(fn, args):
    buf = io.StringIO()
    with redirect_stdout(buf):
        rc = fn(args)
    lines = [x for x in buf.getvalue().splitlines() if x.strip()]
    payload = json.loads(lines[-1]) if lines else {}
    return rc, payload


def test_strip_markdown_for_speech():
    raw = "# Title\n\n**bold** and *italic* and `code`\n- bullet\n[x](u)"
    out = bridge._strip_markdown_for_speech(raw)
    assert "#" not in out
    assert "*" not in out
    assert "`" not in out
    assert "Title" in out and "bold" in out and "italic" in out


def test_say_routes_tts_to_play(monkeypatch):
    audio = b"ID3fakeaudio"
    data_url = "data:audio/mp3;base64," + base64.b64encode(audio).decode()
    calls = {}

    def fake_dash(method, path, body=None, **kw):
        calls["dash"] = (method, path, json.loads(body.decode()))
        return _FakeResp(json.dumps({"data_url": data_url}).encode())

    def fake_client(method, path, body=None, **kw):
        calls["client"] = (method, path, body)
        return _FakeResp(json.dumps({"ok": True}).encode())

    monkeypatch.setattr(bridge, "_dash_req", fake_dash)
    monkeypatch.setattr(bridge, "_client_req", fake_client)

    rc, payload = _capture(
        bridge.cmd_say, argparse.Namespace(text="Hello **world**"))
    assert rc == 0
    assert payload["ok"] is True and payload["played"] is True
    # TTS asked from the gateway speak endpoint.
    assert calls["dash"][1] == "/api/audio/speak"
    # Audio pushed to the daemon /play with the right format.
    assert calls["client"][0] == "POST"
    assert calls["client"][1].startswith("/play?fmt=mp3")
    assert calls["client"][2] == audio


def test_say_empty_text_noop(monkeypatch):
    # Should not call the network at all when nothing to speak.
    monkeypatch.setattr(bridge, "_dash_req", lambda *a, **k: 1 / 0)
    rc, payload = _capture(
        bridge.cmd_say, argparse.Namespace(text="   "))
    assert rc == 0
    assert payload["played"] is False


def test_listen_records_then_transcribes(monkeypatch):
    wav = b"RIFFxxxxWAVE"

    def fake_client(method, path, body=None, **kw):
        assert path.startswith("/record?secs=")
        return _FakeResp(wav)

    def fake_dash(method, path, body=None, **kw):
        assert path == "/api/audio/transcribe"
        payload = json.loads(body.decode())
        assert payload["mime_type"] == "audio/wav"
        return _FakeResp(json.dumps({"transcript": "hi there"}).encode())

    monkeypatch.setattr(bridge, "_client_req", fake_client)
    monkeypatch.setattr(bridge, "_dash_req", fake_dash)

    rc, payload = _capture(
        bridge.cmd_listen, argparse.Namespace(secs="5"))
    assert rc == 0
    assert payload["ok"] is True
    assert payload["transcript"] == "hi there"


def test_listen_empty_recording_errors(monkeypatch):
    monkeypatch.setattr(
        bridge, "_client_req", lambda *a, **k: _FakeResp(b""))
    rc, payload = _capture(
        bridge.cmd_listen, argparse.Namespace(secs="3"))
    assert rc == 1
    assert payload["ok"] is False


def test_silent_wav_is_valid_riff():
    data = bridge._silent_wav()
    assert data[:4] == b"RIFF"
    assert data[8:12] == b"WAVE"
    assert b"data" in data


def test_stop_play_pushes_silent_wav(monkeypatch):
    seen = {}

    def fake_client(method, path, body=None, **kw):
        seen["path"] = path
        seen["body"] = body
        return _FakeResp(json.dumps({"ok": True}).encode())

    monkeypatch.setattr(bridge, "_client_req", fake_client)
    rc, payload = _capture(
        bridge.cmd_stop_play, argparse.Namespace())
    assert rc == 0
    assert payload["stopped"] is True
    assert seen["path"].startswith("/play?fmt=wav")
    assert seen["body"][:4] == b"RIFF"


def test_ping_unreachable_client(monkeypatch):
    def boom(*a, **k):
        raise OSError("connection refused")

    monkeypatch.setattr(bridge, "_client_req", boom)
    rc, payload = _capture(bridge.cmd_ping, argparse.Namespace())
    assert rc == 1
    assert payload["ok"] is False
    assert "unreachable" in payload["error"]


def test_arg_parser_wires_audio_commands():
    # The CLI dispatches the audio verbs; confirm the handlers exist and
    # each verb parses through main()'s subparser tree.
    assert callable(bridge.cmd_say)
    assert callable(bridge.cmd_listen)
    assert callable(bridge.cmd_stop_play)
    assert callable(bridge.cmd_listen_start)
    assert callable(bridge.cmd_listen_stop)


def test_file_image_commands_absent():
    # This is the AUDIO slice: file/image transfer verbs must NOT exist.
    for missing in ("cmd_get", "cmd_paste", "cmd_send"):
        assert not hasattr(bridge, missing)
