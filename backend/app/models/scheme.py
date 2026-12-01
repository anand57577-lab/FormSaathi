"""Scheme model for government welfare schemes."""

from __future__ import annotations

from sqlalchemy import Column, DateTime, Index, JSON, String, Text, func
from sqlalchemy.orm import relationship

from app.core.database import Base


class Scheme(Base):
    """Represents a government welfare scheme.

    Stores scheme metadata, eligibility criteria, required documents,
    and application steps.  The ``id`` is a human-readable slug such as
    ``'post-matric-scholarship'``.
    """

    __tablename__ = "schemes"

    # ── Primary key ──────────────────────────────────────────────────────
    id: str = Column(
        String(100),
        primary_key=True,
        comment="Slug-based identifier, e.g. 'post-matric-scholarship'",
    )

    # ── Core fields ──────────────────────────────────────────────────────
    name: str = Column(String(255), nullable=False)
    slug: str = Column(String(255), unique=True, nullable=False, index=True)
    category: str = Column(String(100), nullable=False, index=True)
    scope: str = Column(
        String(50),
        nullable=False,
        comment="e.g. 'Central', 'Telangana'",
    )

    # ── Descriptive content ──────────────────────────────────────────────
    description: str = Column(Text, nullable=False)
    benefits: str | None = Column(Text, nullable=True)
    purpose: str | None = Column(Text, nullable=True)
    intended_for: str | None = Column(Text, nullable=True)

    # ── Structured data (stored as JSON) ─────────────────────────────────
    eligibility = Column(
        JSON,
        nullable=True,
        comment="List of {label, detail, status} objects",
    )
    documents_required = Column(
        JSON,
        nullable=True,
        comment="List of {id, name, description} objects",
    )
    application_steps = Column(
        JSON,
        nullable=True,
        comment="Ordered list of step description strings",
    )

    # ── External links & verification ────────────────────────────────────
    official_url: str | None = Column(String(500), nullable=True)
    verification_status: str = Column(
        String(50),
        nullable=False,
        default="demo_data",
        comment="One of: verified, needs_verification, demo_data",
    )
    verification_note: str | None = Column(Text, nullable=True)
    source_info: str | None = Column(Text, nullable=True)

    # ── State applicability ──────────────────────────────────────────────
    state_applicability = Column(
        JSON,
        nullable=True,
        comment="List of state names where the scheme applies",
    )

    # ── Timestamps ───────────────────────────────────────────────────────
    last_verified_at = Column(DateTime, nullable=True)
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
    tracked_by = relationship(
        "TrackedScheme",
        back_populates="scheme",
        cascade="all, delete-orphan",
        lazy="selectin",
    )
    preparation_tasks = relationship(
        "PreparationTask",
        back_populates="scheme",
        cascade="all, delete-orphan",
        lazy="selectin",
    )

    # ── Composite index ──────────────────────────────────────────────────
    __table_args__ = (
        Index("ix_schemes_category_scope", "category", "scope"),
    )

    def __repr__(self) -> str:
        return f"<Scheme id={self.id!r} name={self.name!r}>"
