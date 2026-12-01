"""Document checklist endpoints."""

from typing import Optional

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import get_current_user
from app.schemas.document import DocumentCreate, DocumentResponse, DocumentSummary, DocumentUpdate
from app.services import document_service

router = APIRouter(prefix="/documents", tags=["Documents"])


@router.get("", response_model=DocumentSummary)
def list_documents(
    status_filter: Optional[str] = Query(None, alias="status"),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return document_service.get_documents(db, current_user.id, status=status_filter)


@router.post("", response_model=DocumentResponse, status_code=status.HTTP_201_CREATED)
def create_document(
    data: DocumentCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return document_service.create_document(db, current_user.id, data)


@router.patch("/{document_id}", response_model=DocumentResponse)
def update_document(
    document_id: str,
    data: DocumentUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return document_service.update_document(db, current_user.id, document_id, data)


@router.delete("/{document_id}")
def delete_document(
    document_id: str,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    document_service.delete_document(db, current_user.id, document_id)
    return {"detail": "Document deleted"}
