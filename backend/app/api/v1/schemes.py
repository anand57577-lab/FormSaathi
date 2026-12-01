"""Scheme discovery, search, filtering, and details."""

from typing import Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import get_current_user_optional
from app.schemas.scheme import CategoryResponse, SchemeListResponse, SchemeResponse
from app.services import scheme_service

router = APIRouter(prefix="/schemes", tags=["Schemes"])


@router.get("", response_model=SchemeListResponse)
def list_schemes(
    search: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    scope: Optional[str] = Query(None),
    state: Optional[str] = Query(None),
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user_optional),
):
    user_id = current_user.id if current_user else None
    return scheme_service.search_schemes(
        db, search=search, category=category, scope=scope, state=state,
        page=page, page_size=page_size, user_id=user_id,
    )


@router.get("/categories", response_model=CategoryResponse)
def get_categories(db: Session = Depends(get_db)):
    return scheme_service.get_categories(db)


@router.get("/{scheme_id}", response_model=SchemeResponse)
def get_scheme(
    scheme_id: str,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user_optional),
):
    user_id = current_user.id if current_user else None
    return scheme_service.get_scheme_detail(db, scheme_id, user_id=user_id)
