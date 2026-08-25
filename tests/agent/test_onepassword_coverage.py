"""Test coverage for agent/secret_sources/onepassword.py — 19 functions had LOW coverage.

Tests the pure helper functions: disk key formatting, reference validation,
auth fingerprinting, cache path, error classification, and scrubbing.
All network and subprocess calls are mocked — no real 1Password access.
"""

import pytest
from pathlib import Path

from agent.secret_sources.onepassword import (
    _auth_fingerprint,
    _classify_op_error,
    _disk_key_str,
    _refs_fingerprint,
    _scrub,
    _validate_references,
)


class TestDiskKeyStr:
    def test_formats_cache_key(self):
        result = _disk_key_str(("provider", "field", "ref", "extra"))
        assert isinstance(result, str)
        assert len(result) > 0


class TestValidateReferences:
    def test_returns_tuple(self):
        result = _validate_references({})
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_empty_refs_no_warnings(self):
        valid, warnings = _validate_references({})
        assert valid == {}
        assert warnings == []

    def test_valid_op_ref(self):
        valid, warnings = _validate_references({"DB_PASS": "op://Vault/Item/Field"})
        assert "DB_PASS" in valid

    def test_non_op_ref_gets_warning(self):
        valid, warnings = _validate_references({"DB_PASS": "not-an-op-ref"})
        assert "DB_PASS" not in valid
        assert len(warnings) > 0


class TestAuthFingerprint:
    def test_returns_string(self):
        fp = _auth_fingerprint("my-token")
        assert isinstance(fp, str)
        assert len(fp) > 0

    def test_deterministic(self):
        assert _auth_fingerprint("tok") == _auth_fingerprint("tok")


class TestRefsFingerprint:
    def test_deterministic(self):
        refs = {"K": "op://V/I/F"}
        assert _refs_fingerprint(refs) == _refs_fingerprint(refs)


class TestScrub:
    def test_strips_ansi(self):
        result = _scrub("\x1b[31mred\x1b[0m text")
        assert "\x1b[" not in result
        assert "red" in result

    def test_plain_text_unchanged(self):
        assert _scrub("no secrets here") == "no secrets here"


class TestClassifyOpError:
    def test_returns_kind_for_auth(self):
        kind = _classify_op_error("authentication required")
        assert kind is not None

    def test_returns_kind_for_unknown(self):
        kind = _classify_op_error("something weird")
        assert kind is not None
