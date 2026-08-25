"""Regression: the Windows Desktop update hand-off must survive a dead editable finder.

`scripts/desktop-update/windows.ps1` drives `hermes update` as
`python.exe -m hermes_cli.main update`. The venv's editable install maps
top-level packages through a finder file that pins the checkout path it was
installed from. When that checkout was a worktree that has since been deleted
(a campaign lane, a PR branch), the finder still points at the dead path and
every `python -m hermes_cli.main ...` dies before argparse with
``ModuleNotFoundError: No module named 'hermes_cli'``. The update step then
fails, the retry fails identically (it exists for the fresh-code/stale-memory
boundary, not for a dead finder), and the Desktop relaunches on the old code
with no actionable message.

The hand-off now probes ``import hermes_cli`` BEFORE the update step and, when
the probe fails, repairs the editable install in place
(``pip install -e . --no-deps`` — the same finder rewrite `hermes update`
performs on every update) from the install root, then re-probes and fails
closed with a dedicated exit code (7) when the repair did not restore the
import.

This test is source-level because Linux CI cannot execute the PowerShell
hand-off. The invariants it guards are structural: the probe exists, the
repair drives ``$pythonExe`` (never the ``hermes.exe`` shim), the repair runs
from ``$InstallRoot`` (the script inherits the Desktop's cwd, which is
``HERMES_HOME`` — the same class posix.sh guards against), and both failure
paths exit 7 with an actionable message instead of falling into the update
step.
"""

from __future__ import annotations

import re
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parent.parent
WINDOWS_PS1 = REPO_ROOT / "scripts" / "desktop-update" / "windows.ps1"


def _read() -> str:
    return WINDOWS_PS1.read_text(encoding="utf-8")


def _preflight_block() -> str:
    """The editable-install preflight, from its banner to the --keep-stash probe."""
    source = _read()
    match = re.search(
        r"# -- 3a\. Editable-install preflight.*?# --keep-stash: never re-apply",
        source,
        re.DOTALL,
    )
    assert match, (
        "Expected the editable-install preflight block in "
        "scripts/desktop-update/windows.ps1; the hand-off structure changed -- "
        "update this guard."
    )
    return match.group(0)


def test_preflight_probes_the_editable_import_before_the_update_step() -> None:
    block = _preflight_block()

    assert '& $pythonExe -c "import hermes_cli"' in block, (
        "The preflight must probe `import hermes_cli` through $pythonExe before "
        "the update step runs; a dead editable finder otherwise fails the "
        "update and its retry identically."
    )
    assert "$probeOk = ($LASTEXITCODE -eq 0)" in block, (
        "The probe must read the child's exit code; PowerShell does not throw "
        "on a nonzero native exit."
    )


def test_repair_drives_python_not_the_shim() -> None:
    block = _preflight_block()

    assert (
        'Invoke-HermesStep $pythonExe @("-m", "pip", "install", "-e", ".", "--no-deps")'
        in block
    ), (
        "The editable repair must drive $pythonExe, not the hermes.exe shim. "
        "Driving the update through the shim keeps hermes.exe mapped as a "
        "running image, so uv's final shim rewrite fails with os error 32 "
        "(see test_desktop_update_windows_python_handoff.py)."
    )
    assert "Invoke-HermesStep $hermesExe" not in block


def test_repair_runs_from_the_install_root() -> None:
    block = _preflight_block()

    assert "Push-Location -LiteralPath $InstallRoot" in block, (
        "`pip install -e .` resolves the tree it installs from the working "
        "directory, and the hand-off inherits the Desktop's cwd (HERMES_HOME, "
        "not the install root). The repair must Push-Location to $InstallRoot "
        "first — the same class posix.sh guards against."
    )
    assert "Pop-Location" in block, (
        "The repair must restore the original location so the update step "
        "runs from the same cwd the hand-off inherited."
    )


def test_failed_repair_fails_closed_with_exit_7() -> None:
    block = _preflight_block()

    assert block.count("$finalCode = 7") == 2, (
        "Both failure paths (repair failed, repair did not restore the "
        "import) must set the dedicated exit code 7 so the Desktop can "
        "distinguish a broken install from a transient update failure."
    )
    assert "exit $finalCode" in block, (
        "A failed preflight must exit before the update step; falling through "
        "runs the update into the same ModuleNotFoundError wall."
    )
    assert "hermes doctor" in block, (
        "The abort message must point at a real repair path (`hermes doctor` "
        "or reinstall), not a bare failure string."
    )


def test_repair_reprobes_before_proceeding() -> None:
    block = _preflight_block()

    # The re-probe after the repair: a repair that did not restore the import
    # must still fail closed.
    assert block.count('& $pythonExe -c "import hermes_cli"') == 2, (
        "The preflight must re-probe the import after the repair; a repair "
        "that did not restore it is still a broken install."
    )
    assert "editable install repaired; update proceeding" in block, (
        "The success path must log that the repair landed before the update "
        "step runs."
    )
