"""Benefit Readiness Engine endpoints."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import get_current_user
from app.schemas.readiness import OverallReadiness, SchemeReadiness
from app.services import readiness_service

router = APIRouter(prefix="/readiness", tags=["Readiness"])


@router.get("", response_model=OverallReadiness)
def get_overall_readiness(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return readiness_service.get_overall_readiness(db, current_user.id)


@router.get("/{scheme_id}", response_model=SchemeReadiness)
def get_scheme_readiness(
    scheme_id: str,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return readiness_service.get_scheme_readiness(db, current_user.id, scheme_id)
