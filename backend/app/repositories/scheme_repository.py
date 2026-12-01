"""Repository for scheme data access."""

from __future__ import annotations

from typing import List, Optional, Tuple

from sqlalchemy import func, or_
from sqlalchemy.orm import Session

from app.models.scheme import Scheme


def get_all_schemes(
    db: Session,
    search: Optional[str] = None,
    category: Optional[str] = None,
    scope: Optional[str] = None,
    state: Optional[str] = None,
    page: int = 1,
    page_size: int = 20,
) -> Tuple[List[Scheme], int]:
    """Return paginated, filtered schemes."""
    query = db.query(Scheme)

    if search:
        pattern = f"%{search.lower()}%"
        query = query.filter(
            or_(
                func.lower(Scheme.name).like(pattern),
                func.lower(Scheme.description).like(pattern),
                func.lower(Scheme.benefits).like(pattern),
                func.lower(Scheme.category).like(pattern),
                func.lower(Scheme.purpose).like(pattern),
            )
        )

    if category and category != "All":
        query = query.filter(Scheme.category == category)

    if scope and scope != "All":
        query = query.filter(Scheme.scope == scope)

    total = query.count()
    offset = (page - 1) * page_size
    schemes = query.order_by(Scheme.name).offset(offset).limit(page_size).all()
    return schemes, total


def get_scheme_by_id(db: Session, scheme_id: str) -> Optional[Scheme]:
    return db.query(Scheme).filter(Scheme.id == scheme_id).first()


def get_categories(db: Session) -> List[str]:
    rows = db.query(Scheme.category).distinct().order_by(Scheme.category).all()
    return [r[0] for r in rows]


def get_schemes_by_ids(db: Session, scheme_ids: List[str]) -> List[Scheme]:
    if not scheme_ids:
        return []
    return db.query(Scheme).filter(Scheme.id.in_(scheme_ids)).all()
