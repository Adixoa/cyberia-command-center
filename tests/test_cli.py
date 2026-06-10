"""Tests for the cyberia command-line interface."""

import json

from typer.testing import CliRunner

from cyberia_core import __version__
from cyberia_core.cli import app

runner = CliRunner()


def test_help_exits_zero() -> None:
    result = runner.invoke(app, ["--help"])
    assert result.exit_code == 0
    assert "version" in result.output


def test_no_args_shows_help() -> None:
    # Click's `no_args_is_help` prints the help screen but exits with the
    # usage-error code (2): the user gets guidance, scripts get a signal.
    result = runner.invoke(app, [])
    assert result.exit_code == 2
    assert "Usage" in result.output


def test_version_command_prints_version() -> None:
    result = runner.invoke(app, ["version"])
    assert result.exit_code == 0
    assert __version__ in result.output
    assert "offline" in result.output


def test_version_json_is_machine_readable() -> None:
    result = runner.invoke(app, ["version", "--json"])
    assert result.exit_code == 0
    payload = json.loads(result.output)
    assert payload == {
        "name": "CyberIA Command Center",
        "version": __version__,
        "mode": "offline",
    }
