from pydantic import BaseModel, Field
from typing import Optional, List


class AssistantRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=2000)
    language: str = Field(default="en", pattern="^(en|te)$")
    context: Optional[str] = None
    scheme_id: Optional[str] = None


class SchemeReference(BaseModel):
    id: str
    name: str
    relevance: str


class SuggestedAction(BaseModel):
    label: str
    action_type: str  # 'navigate', 'track', 'info'
    target: Optional[str] = None


class AssistantResponse(BaseModel):
    response: str
    language: str
    scheme_references: List[SchemeReference] = []
    suggested_actions: List[SuggestedAction] = []
    source: str = "rule_based"  # 'rule_based', 'ai_provider', 'fallback'
