from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class DocumentCreate(BaseModel):
    document_type_id: str = Field(..., min_length=1, max_length=100)
    document_name: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    status: str = Field(default="verify", pattern="^(ready|missing|verify)$")
    related_schemes: List[str] = []


class DocumentUpdate(BaseModel):
    status: Optional[str] = Field(None, pattern="^(ready|missing|verify)$")
    document_name: Optional[str] = None
    description: Optional[str] = None


class DocumentResponse(BaseModel):
    id: str
    document_type_id: str
    document_name: str
    description: Optional[str] = None
    status: str
    related_schemes: List[str] = []
    updated_at: Optional[datetime] = None

    model_config = {"from_attributes": True}


class DocumentSummary(BaseModel):
    total: int
    ready: int
    missing: int
    verify: int
    documents: List[DocumentResponse]
