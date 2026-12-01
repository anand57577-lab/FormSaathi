"""TrackedScheme model – association between users and schemes they track."""

from __future__ import annotations

from uuid import uuid4

from sqlalchemy import Column, DateTime, ForeignKey, String, Text, UniqueConstraint, func
from sqlalchemy.orm import relationship

from app.core.database import Base


class TrackedScheme(Base):
    """Tracks which schemes a user is monitoring or preparing for.

    Acts as an association table between :class:`User` and :class:`Scheme`
    with additional status metadata.
    """

    __tablename__ = "tracked_schemes"

    # ── Primary key ──────────────────────────────────────────────────────
    id: str = Column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid4()),
    )

    # ── Foreign keys ─────────────────────────────────────────────────────
    user_id: str = Column(
        String(36),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    scheme_id: str = Column(
        String(100),
        ForeignKey("schemes.id", ondelete="CASCADE"),
        nullable=False,
    )

    # ── Status & notes ───────────────────────────────────────────────────
    status: str = Column(
        String(50),
        nullable=False,
        default="tracking",
        comment="One of: tracking, preparing, completed",
    )
    notes: str | None = Column(Text, nullable=True)

    # ── Timestamps ───────────────────────────────────────────────────────
    tracked_at = Column(
        DateTime, nullable=False, server_default=func.now()
    )
    updated_at = Column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )

    # ── Relationships ────────────────────────────────────────────────────
    user = relationship("User", back_populates="tracked_schemes")
    scheme = relationship("Scheme", back_populates="tracked_by")

    # ── Constraints ──────────────────────────────────────────────────────
    __table_args__ = (
        UniqueConstraint("user_id", "scheme_id", name="uq_user_scheme"),
    )

    def __repr__(self) -> str:
        return (
            f"<TrackedScheme user_id={self.user_id!r} "
            f"scheme_id={self.scheme_id!r} status={self.status!r}>"
        )
