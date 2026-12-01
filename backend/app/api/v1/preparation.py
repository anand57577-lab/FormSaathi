"""Preparation roadmap endpoints."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import get_current_user
from app.schemas.preparation import AllPreparation, PreparationTaskResponse, PreparationTaskUpdate, SchemePreparation
from app.services import preparation_service

router = APIRouter(prefix="/preparation", tags=["Preparation"])


@router.get("", response_model=AllPreparation)
def get_all_preparation(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return preparation_service.get_all_preparation(db, current_user.id)


@router.get("/{scheme_id}", response_model=SchemePreparation)
def get_scheme_preparation(
    scheme_id: str,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return preparation_service.get_scheme_preparation(db, current_user.id, scheme_id)


@router.patch("/tasks/{task_id}", response_model=PreparationTaskResponse)
def update_task(
    task_id: str,
    data: PreparationTaskUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return preparation_service.update_task(db, current_user.id, task_id, data.is_completed)
