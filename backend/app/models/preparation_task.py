"""PreparationTask model for scheme application preparation steps."""

from __future__ import annotations

from uuid import uuid4

from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
    UniqueConstraint,
    func,
)
from sqlalchemy.orm import relationship

from app.core.database import Base


class PreparationTask(Base):
    """An ordered task a user must complete when preparing for a scheme.

    Tasks are grouped by ``task_category`` (e.g. *understand*, *documents*,
    *verify*, *apply*) and ordered within each scheme by ``step_order``.
    """

    __tablename__ = "preparation_tasks"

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

    # ── Task details ─────────────────────────────────────────────────────
    task_title: str = Column(String(500), nullable=False)
    task_description: str | None = Column(Text, nullable=True)
    task_category: str | None = Column(
        String(100),
        nullable=True,
        comment="e.g. 'understand', 'documents', 'verify', 'apply'",
    )

    # ── Progress ─────────────────────────────────────────────────────────
    is_completed: bool = Column(Boolean, nullable=False, default=False)
    step_order: int = Column(Integer, nullable=False)
    completed_at = Column(DateTime, nullable=True)

    # ── Timestamps ───────────────────────────────────────────────────────
    updated_at = Column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )

    # ── Relationships ────────────────────────────────────────────────────
    user = relationship("User", back_populates="preparation_tasks")
    scheme = relationship("Scheme", back_populates="preparation_tasks")

    # ── Constraints ──────────────────────────────────────────────────────
    __table_args__ = (
        UniqueConstraint(
            "user_id",
            "scheme_id",
            "step_order",
            name="uq_user_scheme_step",
        ),
    )

    def __repr__(self) -> str:
        return (
            f"<PreparationTask user_id={self.user_id!r} "
            f"scheme_id={self.scheme_id!r} step={self.step_order}>"
        )
