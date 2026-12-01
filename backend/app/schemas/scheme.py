from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class EligibilityItem(BaseModel):
    label: str
    detail: str
    status: str  # match, missing, verify


class SchemeDocument(BaseModel):
    id: str
    name: str
    description: str


class SchemeResponse(BaseModel):
    id: str
    name: str
    slug: str
    category: str
    scope: str
    description: str
    benefits: Optional[str] = None
    purpose: Optional[str] = None
    intended_for: Optional[str] = None
    eligibility: List[EligibilityItem] = []
    documents: List[SchemeDocument] = []
    steps: List[str] = []
    official_url: Optional[str] = None
    verification_status: str
    verification_note: Optional[str] = None
    source_info: Optional[str] = None
    state_applicability: List[str] = []
    is_tracked: bool = False

    model_config = {"from_attributes": True}


class SchemeListResponse(BaseModel):
    schemes: List[SchemeResponse]
    total: int
    page: int
    page_size: int


class TrackedSchemeCreate(BaseModel):
    scheme_id: str


class TrackedSchemeResponse(BaseModel):
    id: str
    scheme_id: str
    scheme: SchemeResponse
    status: str
    notes: Optional[str] = None
    tracked_at: datetime

    model_config = {"from_attributes": True}


class CategoryResponse(BaseModel):
    categories: List[str]
