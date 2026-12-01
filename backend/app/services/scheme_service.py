"""Scheme search, filtering, and detail service."""

from __future__ import annotations

from typing import List, Optional

from sqlalchemy.orm import Session

from app.models.scheme import Scheme
from app.models.tracked_scheme import TrackedScheme
from app.repositories import scheme_repository
from app.schemas.scheme import (
    CategoryResponse,
    EligibilityItem,
    SchemeDocument,
    SchemeListResponse,
    SchemeResponse,
)
from app.core.exceptions import NotFoundException


def _scheme_to_response(
    scheme: Scheme, tracked_ids: Optional[List[str]] = None
) -> SchemeResponse:
    tracked_ids = tracked_ids or []
    return SchemeResponse(
        id=scheme.id,
        name=scheme.name,
        slug=scheme.slug,
        category=scheme.category,
        scope=scheme.scope,
        description=scheme.description,
        benefits=scheme.benefits,
        purpose=scheme.purpose,
        intended_for=scheme.intended_for,
        eligibility=[EligibilityItem(**e) for e in (scheme.eligibility or [])],
        documents=[SchemeDocument(**d) for d in (scheme.documents_required or [])],
        steps=scheme.application_steps or [],
        official_url=scheme.official_url,
        verification_status=scheme.verification_status,
        verification_note=scheme.verification_note,
        source_info=scheme.source_info,
        state_applicability=scheme.state_applicability or [],
        is_tracked=scheme.id in tracked_ids,
    )


def _get_tracked_ids(db: Session, user_id: Optional[str]) -> List[str]:
    if not user_id:
        return []
    rows = db.query(TrackedScheme.scheme_id).filter(TrackedScheme.user_id == user_id).all()
    return [r[0] for r in rows]


def search_schemes(
    db: Session,
    search: Optional[str] = None,
    category: Optional[str] = None,
    scope: Optional[str] = None,
    state: Optional[str] = None,
    page: int = 1,
    page_size: int = 20,
    user_id: Optional[str] = None,
) -> SchemeListResponse:
    schemes, total = scheme_repository.get_all_schemes(
        db, search=search, category=category, scope=scope, state=state,
        page=page, page_size=page_size,
    )
    tracked_ids = _get_tracked_ids(db, user_id)
    return SchemeListResponse(
        schemes=[_scheme_to_response(s, tracked_ids) for s in schemes],
        total=total,
        page=page,
        page_size=page_size,
    )


def get_scheme_detail(
    db: Session, scheme_id: str, user_id: Optional[str] = None
) -> SchemeResponse:
    scheme = scheme_repository.get_scheme_by_id(db, scheme_id)
    if not scheme:
        raise NotFoundException(f"Scheme '{scheme_id}' not found")
    tracked_ids = _get_tracked_ids(db, user_id)
    return _scheme_to_response(scheme, tracked_ids)


def get_categories(db: Session) -> CategoryResponse:
    cats = scheme_repository.get_categories(db)
    return CategoryResponse(categories=cats)
