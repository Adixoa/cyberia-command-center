"""Application settings loaded from environment variables (no hardcoded secrets)."""

from typing import Literal

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

LogLevel = Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]


class Settings(BaseSettings):
    """Runtime configuration.

    Values come from environment variables prefixed with ``CYBERIA_``,
    or from a local ``.env`` file (never committed to git).
    """

    model_config = SettingsConfigDict(
        env_prefix="CYBERIA_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "CyberIA Command Center"
    log_level: LogLevel = "INFO"

    @field_validator("log_level", mode="before")
    @classmethod
    def _uppercase_level(cls, value: object) -> object:
        """Accept lowercase values such as ``info`` from the environment."""
        if isinstance(value, str):
            return value.upper()
        return value


def get_settings() -> Settings:
    """Build settings from the current environment."""
    return Settings()
