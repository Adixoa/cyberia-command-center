"""Command-line interface for CyberIA Command Center."""

from typing import Annotated

import typer

from cyberia_core import __version__
from cyberia_core.config import get_settings
from cyberia_core.logging_setup import setup_logging
from cyberia_core.models import AppInfo

app = typer.Typer(
    name="cyberia",
    help="CyberIA Command Center - defensive, offline-first SOC tooling.",
    no_args_is_help=True,
    add_completion=False,
)


@app.callback()
def main() -> None:
    """Configure logging before any command runs."""
    settings = get_settings()
    setup_logging(settings.log_level)


@app.command()
def version(
    json_output: Annotated[
        bool,
        typer.Option("--json", help="Print machine-readable JSON output."),
    ] = False,
) -> None:
    """Show application name, version and execution mode."""
    settings = get_settings()
    info = AppInfo(name=settings.app_name, version=__version__)
    if json_output:
        typer.echo(info.model_dump_json(indent=2))
    else:
        typer.echo(f"{info.name} v{info.version} ({info.mode})")
