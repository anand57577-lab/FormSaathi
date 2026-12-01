"""Tracked schemes — track, untrack, list tracked schemes."""

from typing import List

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.exceptions import NotFoundException, ValidationException
from app.core.security import get_current_user
from app.models.document import UserDocument
from app.models.preparation_task import PreparationTask
from app.models.scheme import Scheme
from app.models.tracked_scheme import TrackedScheme
from app.schemas.scheme import SchemeResponse, TrackedSchemeCreate, TrackedSchemeResponse
from app.services import document_service, preparation_service
from app.services.scheme_service import _scheme_to_response

router = APIRouter(prefix="/tracked-schemes", tags=["Tracked Schemes"])


@router.get("", response_model=List[TrackedSchemeResponse])
def list_tracked(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    entries = (
        db.query(TrackedScheme)
        .filter(TrackedScheme.user_id == current_user.id)
        .order_by(TrackedScheme.tracked_at.desc())
        .all()
    )
    tracked_ids = [e.scheme_id for e in entries]
    result = []
    for entry in entries:
        scheme = db.query(Scheme).filter(Scheme.id == entry.scheme_id).first()
        if scheme:
            result.append(
                TrackedSchemeResponse(
                    id=entry.id,
                    scheme_id=entry.scheme_id,
                    scheme=_scheme_to_response(scheme, tracked_ids),
                    status=entry.status,
                    notes=entry.notes,
                    tracked_at=entry.tracked_at,
                )
            )
    return result


@router.post("", response_model=TrackedSchemeResponse, status_code=status.HTTP_201_CREATED)
def track_scheme(
    data: TrackedSchemeCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    # Check scheme exists
    scheme = db.query(Scheme).filter(Scheme.id == data.scheme_id).first()
    if not scheme:
        raise NotFoundException(f"Scheme '{data.scheme_id}' not found")

    # Check not already tracked
    existing = (
        db.query(TrackedScheme)
        .filter(TrackedScheme.user_id == current_user.id, TrackedScheme.scheme_id == data.scheme_id)
        .first()
    )
    if existing:
        raise ValidationException("Scheme is already tracked")

    # Create tracking entry
    from uuid import uuid4

    entry = TrackedScheme(
        id=str(uuid4()),
        user_id=current_user.id,
        scheme_id=data.scheme_id,
        status="tracking",
    )
    db.add(entry)
    db.commit()
    db.refresh(entry)

    # Create document checklist entries and preparation tasks
    document_service.ensure_scheme_documents(db, current_user.id, data.scheme_id)
    preparation_service.ensure_preparation_tasks(db, current_user.id, data.scheme_id)

    tracked_ids = [data.scheme_id]
    return TrackedSchemeResponse(
        id=entry.id,
        scheme_id=entry.scheme_id,
        scheme=_scheme_to_response(scheme, tracked_ids),
        status=entry.status,
        notes=entry.notes,
        tracked_at=entry.tracked_at,
    )


@router.delete("/{scheme_id}", status_code=status.HTTP_200_OK)
def untrack_scheme(
    scheme_id: str,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    entry = (
        db.query(TrackedScheme)
        .filter(TrackedScheme.user_id == current_user.id, TrackedScheme.scheme_id == scheme_id)
        .first()
    )
    if not entry:
        raise NotFoundException("Scheme is not tracked")

    # Delete associated preparation tasks
    db.query(PreparationTask).filter(
        PreparationTask.user_id == current_user.id,
        PreparationTask.scheme_id == scheme_id,
    ).delete()

    db.delete(entry)
    db.commit()
    return {"detail": "Scheme untracked"}
