"""Repository for user data access."""

from __future__ import annotations

from typing import Any, Optional
from uuid import uuid4

from sqlalchemy.orm import Session

from app.models.user import User


def create_user(
    db: Session,
    display_name: str,
    email: str,
    hashed_password: str,
    **kwargs: Any,
) -> User:
    user = User(
        id=str(uuid4()),
        display_name=display_name,
        email=email,
        hashed_password=hashed_password,
        **kwargs,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def get_user_by_email(db: Session, email: str) -> Optional[User]:
    return db.query(User).filter(User.email == email).first()


def get_user_by_id(db: Session, user_id: str) -> Optional[User]:
    return db.query(User).filter(User.id == user_id).first()


def update_user(db: Session, user_id: str, **updates: Any) -> Optional[User]:
    user = get_user_by_id(db, user_id)
    if not user:
        return None
    for key, value in updates.items():
        if value is not None and hasattr(user, key):
            setattr(user, key, value)
    db.commit()
    db.refresh(user)
    return user
