"""User registration, login, and profile management."""

from __future__ import annotations

from sqlalchemy.orm import Session

from app.core.exceptions import NotFoundException, UnauthorizedException, ValidationException
from app.core.security import create_access_token, hash_password, verify_password
from app.repositories import user_repository
from app.schemas.user import (
    TokenResponse,
    UserLogin,
    UserRegister,
    UserResponse,
    UserUpdate,
)


def _user_to_response(user) -> UserResponse:
    return UserResponse(
        id=user.id,
        display_name=user.display_name,
        email=user.email,
        preferred_language=user.preferred_language,
        state=user.state,
        district=user.district,
        larger_text=user.larger_text,
        reduced_motion=user.reduced_motion,
        text_fallback=user.text_fallback,
        voice_enabled=user.voice_enabled,
        created_at=user.created_at,
    )


def register_user(db: Session, data: UserRegister) -> TokenResponse:
    existing = user_repository.get_user_by_email(db, data.email.lower())
    if existing:
        raise ValidationException("An account with this email already exists")

    hashed = hash_password(data.password)
    user = user_repository.create_user(
        db,
        display_name=data.display_name,
        email=data.email.lower(),
        hashed_password=hashed,
        preferred_language=data.preferred_language,
        state=data.state,
    )

    token = create_access_token({"sub": user.id})
    return TokenResponse(
        access_token=token,
        user=_user_to_response(user),
    )


def login_user(db: Session, data: UserLogin) -> TokenResponse:
    user = user_repository.get_user_by_email(db, data.email.lower())
    if not user or not verify_password(data.password, user.hashed_password):
        raise UnauthorizedException("Invalid email or password")

    token = create_access_token({"sub": user.id})
    return TokenResponse(
        access_token=token,
        user=_user_to_response(user),
    )


def get_profile(db: Session, user_id: str) -> UserResponse:
    user = user_repository.get_user_by_id(db, user_id)
    if not user:
        raise NotFoundException("User not found")
    return _user_to_response(user)


def update_profile(db: Session, user_id: str, data: UserUpdate) -> UserResponse:
    updates = data.model_dump(exclude_unset=True)
    if not updates:
        return get_profile(db, user_id)

    user = user_repository.update_user(db, user_id, **updates)
    if not user:
        raise NotFoundException("User not found")
    return _user_to_response(user)
