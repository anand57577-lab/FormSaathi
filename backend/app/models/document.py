"""UserDocument model for tracking user document readiness."""

from __future__ import annotations

from uuid import uuid4

from sqlalchemy import Column, DateTime, ForeignKey, JSON, String, Text, UniqueConstraint, func
from sqlalchemy.orm import relationship

from app.core.database import Base


class UserDocument(Base):
    """Tracks the readiness of documents a user needs for scheme applications.

    Each record maps a user to a specific document type (e.g. ``'aadhaar'``,
    ``'income'``), recording its current status and which schemes require it.
    """

    __tablename__ = "user_documents"

    # ── Primary key ──────────────────────────────────────────────────────
    id: str = Column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid4()),
    )

    # ── Foreign key ──────────────────────────────────────────────────────
    user_id: str = Column(
        String(36),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    # ── Document info ────────────────────────────────────────────────────
    document_type_id: str = Column(
        String(100),
        nullable=False,
        comment="Canonical type identifier, e.g. 'aadhaar', 'income'",
    )
    document_name: str = Column(String(255), nullable=False)
    description: str | None = Column(Text, nullable=True)

    # ── Status ───────────────────────────────────────────────────────────
    status: str = Column(
        String(50),
        nullable=False,
        default="verify",
        comment="One of: ready, missing, verify",
    )

    # ── Related schemes ──────────────────────────────────────────────────
    related_schemes = Column(
        JSON,
        nullable=True,
        comment="List of scheme IDs that require this document",
    )

    # ── Timestamps ───────────────────────────────────────────────────────
    updated_at = Column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )

    # ── Relationships ────────────────────────────────────────────────────
    user = relationship("User", back_populates="documents")

    # ── Constraints ──────────────────────────────────────────────────────
    __table_args__ = (
        UniqueConstraint(
            "user_id",
            "document_type_id",
            name="uq_user_document_type",
        ),
    )

    def __repr__(self) -> str:
        return (
            f"<UserDocument user_id={self.user_id!r} "
            f"type={self.document_type_id!r} status={self.status!r}>"
        )
