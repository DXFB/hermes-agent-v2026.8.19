"""Tests for `hermes install shellctl` (SSH audio bridge installer).

Covers token generation/reuse, asset copy, `--print-client`, and that the
printed guidance includes the RemoteForward snippet + the 4 install steps.
No real network or audio devices are touched.
"""
from __future__ import annotations

import argparse
import importlib
import io
import os
from contextlib import redirect_stdout

import pytest

install_cmd = importlib.import_module("hermes_cli.install_cmd")


@pytest.fixture
def home(tmp_path, monkeypatch):
    """Point HERMES_HOME at a temp dir and reload module-level paths."""
    monkeypatch.setenv("HERMES_HOME", str(tmp_path))
    importlib.reload(install_cmd)
    yield tmp_path
    # Restore defaults for other tests.
    monkeypatch.delenv("HERMES_HOME", raising=False)
    importlib.reload(install_cmd)


def _run(**kw):
    ns = argparse.Namespace(
        print_client=kw.get("print_client", False),
        port=kw.get("port", 8765),
        ssh_host=kw.get("ssh_host", ""),
    )
    buf = io.StringIO()
    with redirect_stdout(buf):
        rc = install_cmd.cmd_install_shellctl(ns)
    return rc, buf.getvalue()


def test_install_prints_steps_and_forward(home):
    rc, out = _run(ssh_host="myec2", port=8765)
    assert rc == 0
    # All four guided steps appear.
    for step in ("STEP 1", "STEP 2", "STEP 3", "STEP 4"):
        assert step in out
    # The reverse-forward line for the host is present.
    assert "RemoteForward 127.0.0.1:8765 127.0.0.1:8765" in out
    assert "Host myec2" in out
    # Voice commands are advertised.
    assert "/say" in out and "/listen" in out


def test_install_custom_port(home):
    rc, out = _run(ssh_host="box", port=9000)
    assert rc == 0
    assert "RemoteForward 127.0.0.1:9000 127.0.0.1:9000" in out


def test_token_generated_then_reused(home):
    rc1, out1 = _run()
    assert rc1 == 0
    tok_file = home / "shellctl" / "bridge-token"
    assert tok_file.is_file()
    tok = tok_file.read_text(encoding="utf-8").strip()
    assert tok
    # 0600 perms on the secret.
    assert (tok_file.stat().st_mode & 0o777) == 0o600
    # Second run reuses the same token.
    rc2, out2 = _run()
    assert rc2 == 0
    assert tok in out2


def test_bridge_env_persisted(home):
    rc, _ = _run(port=8765)
    assert rc == 0
    cfg = home / "shellctl" / "bridge.env"
    assert cfg.is_file()
    body = cfg.read_text(encoding="utf-8")
    assert "HERMES_SHELLCTL_URL=http://127.0.0.1:8765" in body
    assert "HERMES_SHELLCTL_PORT=8765" in body
    assert (cfg.stat().st_mode & 0o777) == 0o600


def test_assets_copied(home):
    rc, _ = _run()
    assert rc == 0
    sc = home / "shellctl" / "hermes-shellctl"
    br = home / "shellctl" / "hermes-shellbridge"
    assert sc.is_file() and br.is_file()
    # Executable bit set.
    assert os.access(sc, os.X_OK)
    assert os.access(br, os.X_OK)


def test_print_client_emits_daemon_source(home):
    ns = argparse.Namespace(print_client=True, port=8765, ssh_host="")
    buf = io.StringIO()
    with redirect_stdout(buf):
        rc = install_cmd.cmd_install_shellctl(ns)
    out = buf.getvalue()
    assert rc == 0
    # The printed client is the real daemon script.
    assert "hermes-shellctl" in out
    assert "def cmd_daemon" in out


def test_register_cli_builds_shellctl_subparser():
    parser = argparse.ArgumentParser()
    install_cmd.register_cli(parser)
    args = parser.parse_args(
        ["shellctl", "--ssh-host", "h", "--port", "8765"])
    assert args.ssh_host == "h"
    assert args.port == 8765
    assert args.func is install_cmd.cmd_install_shellctl
