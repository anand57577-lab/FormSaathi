from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class UserRegister(BaseModel):
    display_name: str = Field(..., min_length=2, max_length=100)
    email: str = Field(..., min_length=5, max_length=255)  # Use str, not EmailStr to avoid extra dep
    password: str = Field(..., min_length=6, max_length=100)
    preferred_language: str = Field(default="en", pattern="^(en|te)$")
    state: str = Field(default="Telangana", max_length=100)


class UserLogin(BaseModel):
    email: str
    password: str


class UserResponse(BaseModel):
    id: str
    display_name: str
    email: str
    preferred_language: str
    state: str
    district: Optional[str] = None
    larger_text: bool
    reduced_motion: bool
    text_fallback: bool
    voice_enabled: bool
    created_at: datetime

    model_config = {"from_attributes": True}


class UserUpdate(BaseModel):
    display_name: Optional[str] = Field(None, min_length=2, max_length=100)
    preferred_language: Optional[str] = Field(None, pattern="^(en|te)$")
    state: Optional[str] = Field(None, max_length=100)
    district: Optional[str] = Field(None, max_length=100)
    larger_text: Optional[bool] = None
    reduced_motion: Optional[bool] = None
    text_fallback: Optional[bool] = None
    voice_enabled: Optional[bool] = None


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserResponse
