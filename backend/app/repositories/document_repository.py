"""Repository for user document data access."""

from __future__ import annotations

from typing import Any, List, Optional
from uuid import uuid4

from sqlalchemy.orm import Session

from app.models.document import UserDocument


def get_user_documents(
    db: Session, user_id: str, status_filter: Optional[str] = None
) -> List[UserDocument]:
    query = db.query(UserDocument).filter(UserDocument.user_id == user_id)
    if status_filter and status_filter != "all":
        query = query.filter(UserDocument.status == status_filter)
    return query.order_by(UserDocument.document_name).all()


def get_document_by_id(
    db: Session, document_id: str, user_id: str
) -> Optional[UserDocument]:
    return (
        db.query(UserDocument)
        .filter(UserDocument.id == document_id, UserDocument.user_id == user_id)
        .first()
    )


def create_document(
    db: Session,
    user_id: str,
    document_type_id: str,
    document_name: str,
    description: Optional[str] = None,
    status: str = "verify",
    related_schemes: Optional[List[str]] = None,
) -> UserDocument:
    doc = UserDocument(
        id=str(uuid4()),
        user_id=user_id,
        document_type_id=document_type_id,
        document_name=document_name,
        description=description,
        status=status,
        related_schemes=related_schemes or [],
    )
    db.add(doc)
    db.commit()
    db.refresh(doc)
    return doc


def update_document(
    db: Session, document_id: str, user_id: str, **updates: Any
) -> Optional[UserDocument]:
    doc = get_document_by_id(db, document_id, user_id)
    if not doc:
        return None
    for key, value in updates.items():
        if value is not None and hasattr(doc, key):
            setattr(doc, key, value)
    db.commit()
    db.refresh(doc)
    return doc


def delete_document(db: Session, document_id: str, user_id: str) -> bool:
    doc = get_document_by_id(db, document_id, user_id)
    if not doc:
        return False
    db.delete(doc)
    db.commit()
    return True


def get_or_create_document(
    db: Session,
    user_id: str,
    document_type_id: str,
    document_name: str,
    description: Optional[str] = None,
    related_schemes: Optional[List[str]] = None,
) -> UserDocument:
    existing = (
        db.query(UserDocument)
        .filter(
            UserDocument.user_id == user_id,
            UserDocument.document_type_id == document_type_id,
        )
        .first()
    )
    if existing:
        # Merge related schemes
        current_schemes = existing.related_schemes or []
        new_schemes = related_schemes or []
        merged = list(set(current_schemes + new_schemes))
        if merged != current_schemes:
            existing.related_schemes = merged
            db.commit()
            db.refresh(existing)
        return existing
    return create_document(
        db, user_id, document_type_id, document_name, description, "verify", related_schemes
    )
