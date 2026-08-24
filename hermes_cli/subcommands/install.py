"""``hermes install`` subcommand parser.

Attaches the ``install`` command that sets up the SSH-layer audio bridge
client (shellctl). Kept as a thin builder so ``main.py`` stays free of the
argparse body; the actual handlers live in ``hermes_cli/install_cmd.py``.
"""
from __future__ import annotations


def build_install_parser(subparsers) -> None:
    """Attach the ``install`` subcommand to ``subparsers``."""
    install_parser = subparsers.add_parser(
        "install",
        help="Install optional Hermes companions (e.g. the SSH audio "
             "bridge)",
        description=(
            "Install optional Hermes companion tools. `hermes install "
            "shellctl` sets up the SSH-layer bridge so a remote TUI can "
            "drive the microphone and speakers on your local machine "
            "(TTS playback + mic capture) over your existing SSH "
            "connection."
        ),
    )
    from hermes_cli.install_cmd import (
        register_cli as _install_register,
        install_command,
    )
    _install_register(install_parser)
    install_parser.set_defaults(func=install_command)
