"""Document checklist management service."""

from __future__ import annotations

from typing import List, Optional

from sqlalchemy.orm import Session

from app.core.exceptions import NotFoundException
from app.models.scheme import Scheme
from app.repositories import document_repository
from app.schemas.document import (
    DocumentCreate,
    DocumentResponse,
    DocumentSummary,
    DocumentUpdate,
)


def _doc_to_response(doc) -> DocumentResponse:
    return DocumentResponse(
        id=doc.id,
        document_type_id=doc.document_type_id,
        document_name=doc.document_name,
        description=doc.description,
        status=doc.status,
        related_schemes=doc.related_schemes or [],
        updated_at=doc.updated_at,
    )


def get_documents(
    db: Session, user_id: str, status: Optional[str] = None
) -> DocumentSummary:
    docs = document_repository.get_user_documents(db, user_id, status_filter=status)
    all_docs = document_repository.get_user_documents(db, user_id) if status else docs
    ready = sum(1 for d in all_docs if d.status == "ready")
    missing = sum(1 for d in all_docs if d.status == "missing")
    verify = sum(1 for d in all_docs if d.status == "verify")
    return DocumentSummary(
        total=len(all_docs),
        ready=ready,
        missing=missing,
        verify=verify,
        documents=[_doc_to_response(d) for d in docs],
    )


def create_document(
    db: Session, user_id: str, data: DocumentCreate
) -> DocumentResponse:
    doc = document_repository.create_document(
        db,
        user_id=user_id,
        document_type_id=data.document_type_id,
        document_name=data.document_name,
        description=data.description,
        status=data.status,
        related_schemes=data.related_schemes,
    )
    return _doc_to_response(doc)


def update_document(
    db: Session, user_id: str, document_id: str, data: DocumentUpdate
) -> DocumentResponse:
    updates = data.model_dump(exclude_unset=True)
    doc = document_repository.update_document(db, document_id, user_id, **updates)
    if not doc:
        raise NotFoundException("Document not found")
    return _doc_to_response(doc)


def delete_document(db: Session, user_id: str, document_id: str) -> bool:
    deleted = document_repository.delete_document(db, document_id, user_id)
    if not deleted:
        raise NotFoundException("Document not found")
    return True


def ensure_scheme_documents(
    db: Session, user_id: str, scheme_id: str
) -> List[DocumentResponse]:
    """Create document checklist entries for a tracked scheme if they don't exist."""
    scheme = db.query(Scheme).filter(Scheme.id == scheme_id).first()
    if not scheme or not scheme.documents_required:
        return []

    results = []
    for doc_info in scheme.documents_required:
        doc = document_repository.get_or_create_document(
            db,
            user_id=user_id,
            document_type_id=doc_info["id"],
            document_name=doc_info["name"],
            description=doc_info.get("description"),
            related_schemes=[scheme_id],
        )
        results.append(_doc_to_response(doc))
    return results
