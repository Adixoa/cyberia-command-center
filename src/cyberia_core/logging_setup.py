"""Structured logging configuration for the CLI.

Named ``logging_setup`` rather than ``logging`` to avoid shadowing the
standard-library module (ruff flake8-builtins rule A005).
"""

import logging
import sys

LOG_FORMAT = "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"
DATE_FORMAT = "%Y-%m-%dT%H:%M:%S%z"


def setup_logging(level: str = "INFO") -> logging.Logger:
    """Configure application-wide logging and return the project logger.

    Logs are written to stderr so that command output on stdout stays
    clean and machine-parseable (JSON-friendly CLI design).
    """
    logging.basicConfig(
        level=level,
        format=LOG_FORMAT,
        datefmt=DATE_FORMAT,
        stream=sys.stderr,
        force=True,
    )
    return logging.getLogger("cyberia")
