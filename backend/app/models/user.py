"""User model for FormSaathi Voice application."""

from __future__ import annotations

from uuid import uuid4

from sqlalchemy import Boolean, Column, DateTime, String, func
from sqlalchemy.orm import relationship

from app.core.database import Base


class User(Base):
    """Represents a registered user of the FormSaathi platform.

    Stores profile information, accessibility preferences, and locale settings.
    """

    __tablename__ = "users"

    # ── Primary key ──────────────────────────────────────────────────────
    id: str = Column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid4()),
        comment="UUID v4 stored as string for SQLite compatibility",
    )

    # ── Profile ──────────────────────────────────────────────────────────
    display_name: str = Column(String(100), nullable=False)
    email: str = Column(
        String(255), unique=True, nullable=False, index=True
    )
    hashed_password: str = Column(String(255), nullable=False)

    # ── Locale & region ──────────────────────────────────────────────────
    preferred_language: str = Column(String(5), nullable=False, default="en")
    state: str = Column(String(100), nullable=False, default="Telangana")
    district: str | None = Column(String(100), nullable=True)

    # ── Account status ────────────────────────────────────────────────────
    is_active: bool = Column(Boolean, nullable=False, default=True)

    # ── Accessibility preferences ────────────────────────────────────────
    larger_text: bool = Column(Boolean, nullable=False, default=False)
    reduced_motion: bool = Column(Boolean, nullable=False, default=False)
    text_fallback: bool = Column(Boolean, nullable=False, default=True)
    voice_enabled: bool = Column(Boolean, nullable=False, default=True)

    # ── Timestamps ───────────────────────────────────────────────────────
    created_at = Column(
        DateTime, nullable=False, server_default=func.now()
    )
    updated_at = Column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )

    # ── Relationships ────────────────────────────────────────────────────
    tracked_schemes = relationship(
        "TrackedScheme",
        back_populates="user",
        cascade="all, delete-orphan",
        lazy="selectin",
    )
    documents = relationship(
        "UserDocument",
        back_populates="user",
        cascade="all, delete-orphan",
        lazy="selectin",
    )
    preparation_tasks = relationship(
        "PreparationTask",
        back_populates="user",
        cascade="all, delete-orphan",
        lazy="selectin",
    )

    def __repr__(self) -> str:
        return f"<User id={self.id!r} email={self.email!r}>"
