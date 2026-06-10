"""Core data models shared across the application."""

from typing import Literal

from pydantic import BaseModel, Field


class AppInfo(BaseModel):
    """Application metadata exposed by ``cyberia version``."""

    name: str = Field(description="Human-readable application name.")
    version: str = Field(description="Installed package version.")
    mode: Literal["offline"] = Field(
        default="offline",
        description="Execution mode. Sprint 0 performs no network calls.",
    )
