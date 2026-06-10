"""Tests for core models and settings."""

import pytest
from pydantic import ValidationError

from cyberia_core.config import Settings
from cyberia_core.models import AppInfo


def test_app_info_serializes_expected_fields() -> None:
    info = AppInfo(name="CyberIA Command Center", version="0.1.0")
    assert info.model_dump() == {
        "name": "CyberIA Command Center",
        "version": "0.1.0",
        "mode": "offline",
    }


def test_app_info_requires_name_and_version() -> None:
    with pytest.raises(ValidationError):
        AppInfo()  # type: ignore[call-arg]


def test_settings_app_name_overridable_via_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("CYBERIA_APP_NAME", "CyberIA Test Instance")
    assert Settings().app_name == "CyberIA Test Instance"


def test_settings_normalize_lowercase_log_level(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("CYBERIA_LOG_LEVEL", "debug")
    assert Settings().log_level == "DEBUG"


def test_settings_reject_invalid_log_level(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("CYBERIA_LOG_LEVEL", "verbose")
    with pytest.raises(ValidationError):
        Settings()
