"""Test coverage for tools/skills_sync.py — path and manifest helpers."""
import json
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest

from tools.skills_sync import (
    _hermes_home,
    _skills_dir,
    _manifest_file,
    _build_external_skill_index,
    _read_manifest,
    _read_suppressed_names,
)


@pytest.fixture
def fake_home(tmp_path, monkeypatch):
    monkeypatch.setenv("HERMES_HOME", str(tmp_path))
    (tmp_path / "skills").mkdir()
    return tmp_path


class TestPaths:
    def test_hermes_home(self, fake_home):
        assert _hermes_home() == fake_home

    def test_skills_dir(self, fake_home):
        assert _skills_dir() == fake_home / "skills"

    def test_manifest_file(self, fake_home):
        assert ".bundled_manifest" in str(_manifest_file())


class TestBuildExternalIndex:
    def test_empty_dir(self, fake_home):
        result = _build_external_skill_index()
        assert isinstance(result, set)

    def test_with_skills(self, fake_home):
        skills = fake_home / "skills"
        for name in ["alpha", "beta"]:
            d = skills / name
            d.mkdir()
            (d / "SKILL.md").write_text("---\nname: " + name + "\n---\n", encoding="utf-8")
        result = _build_external_skill_index()
        assert isinstance(result, set)


class TestReadManifest:
    def test_missing_manifest(self, fake_home):
        assert _read_manifest() == {}

    def test_valid_manifest(self, fake_home):
        mf = _skills_dir() / ".bundled_manifest"
        mf.parent.mkdir(parents=True, exist_ok=True)
        mf.write_text(json.dumps({"skill-a": "abc123"}), encoding="utf-8")
        assert _read_manifest() == {"skill-a": "abc123"}


class TestReadSuppressedNames:
    def test_missing_file(self, fake_home):
        assert _read_suppressed_names() == set()
