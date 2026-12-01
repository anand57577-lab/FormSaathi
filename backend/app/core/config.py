"""Application configuration loaded from environment variables."""

from __future__ import annotations

import json
from typing import List, Optional

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Central application settings.

    Values are loaded from a `.env` file (if present) and can be overridden by
    real environment variables.  Required fields that have no default will cause
    a validation error at import time if they are missing.
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # ── Application ──────────────────────────────────────────────────────
    APP_NAME: str = "FormSaathi Voice"
    APP_ENV: str = "development"
    DEBUG: bool = True

    # ── Backend ──────────────────────────────────────────────────────────
    BACKEND_HOST: str = "0.0.0.0"
    BACKEND_PORT: int = 8000
    API_PREFIX: str = "/api/v1"

    # ── Frontend / CORS ──────────────────────────────────────────────────
    FRONTEND_ORIGIN: str = "http://localhost:8443"
    CORS_ORIGINS: List[str] = ["http://localhost:8443", "http://localhost:5173"]

    @field_validator("CORS_ORIGINS", mode="before")
    @classmethod
    def _parse_cors_origins(cls, v: object) -> List[str]:
        """Accept a JSON-encoded string **or** a real list."""
        if isinstance(v, str):
            try:
                parsed = json.loads(v)
                if isinstance(parsed, list):
                    return [str(item) for item in parsed]
            except (json.JSONDecodeError, TypeError):
                # Fallback: treat as a single comma-separated string
                return [origin.strip() for origin in v.split(",") if origin.strip()]
        if isinstance(v, list):
            return [str(item) for item in v]
        return v  # type: ignore[return-value]

    # ── Database ─────────────────────────────────────────────────────────
    DATABASE_URL: str = "sqlite:///./formsaathi.db"

    @field_validator("DATABASE_URL", mode="after")
    @classmethod
    def _normalise_sqlite_url(cls, v: str) -> str:
        """SQLAlchemy 2.x requires ``sqlite+aiosqlite://`` or ``sqlite:///``
        but *not* ``sqlite+psycopg2://``.  This just ensures the value is
        usable as-is."""
        return v

    # ── Authentication ───────────────────────────────────────────────────
    JWT_SECRET_KEY: str = "change-this-to-a-random-secret-in-production"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440  # 24 hours

    # ── AI Provider (optional) ───────────────────────────────────────────
    AI_PROVIDER: str = "none"
    AI_API_KEY: Optional[str] = None
    AI_MODEL: Optional[str] = None
    AI_BASE_URL: Optional[str] = None

    # ── Derived helpers ──────────────────────────────────────────────────
    @property
    def is_sqlite(self) -> bool:
        """Return *True* when the configured database is SQLite."""
        return self.DATABASE_URL.startswith("sqlite")

    @property
    def is_production(self) -> bool:
        return self.APP_ENV == "production"


# Singleton – validated on first import so mis-configurations surface early.
settings = Settings()
