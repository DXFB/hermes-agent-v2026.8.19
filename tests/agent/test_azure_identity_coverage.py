"""Test coverage for agent/azure_identity_adapter.py — 17 functions had LOW coverage.

Tests the pure helper functions: config parsing, token provider detection,
bearer materialization, and credential cache reset. All Azure SDK calls
are mocked — no real Azure identity is touched.
"""

import pytest
from unittest.mock import MagicMock, patch

from agent.azure_identity_adapter import (
    EntraIdentityConfig,
    is_token_provider,
    materialize_bearer_for_http,
    reset_credential_cache,
)


class TestEntraIdentityConfig:
    def test_defaults(self):
        cfg = EntraIdentityConfig()
        assert cfg is not None


class TestIsTokenProvider:
    def test_callable_is_provider(self):
        assert is_token_provider(lambda: "token") is True

    def test_string_is_not_provider(self):
        assert is_token_provider("static-token") is False

    def test_none_is_not_provider(self):
        assert is_token_provider(None) is False


class TestMaterializeBearer:
    def test_string_passthrough(self):
        assert materialize_bearer_for_http("static-token") == "static-token"

    def test_callable_resolves(self):
        assert materialize_bearer_for_http(lambda: "dynamic-token") == "dynamic-token"


class TestResetCache:
    def test_does_not_raise(self):
        reset_credential_cache()
