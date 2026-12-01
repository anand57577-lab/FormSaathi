from pydantic import BaseModel
from typing import List, Optional


class ReadinessItem(BaseModel):
    item_name: str
    item_type: str  # 'document' or 'task'
    status: str  # 'completed', 'missing', 'pending_verification'
    category: str


class SchemeReadiness(BaseModel):
    scheme_id: str
    scheme_name: str
    category: str
    scope: str
    preparation_progress: int  # 0-100
    documents_ready: int
    documents_total: int
    tasks_completed: int
    tasks_total: int
    items: List[ReadinessItem]
    next_action: Optional[str] = None
    disclaimer: str = "Preparation progress indicates how much of your application preparation is complete. It does not determine eligibility or guarantee approval."


class OverallReadiness(BaseModel):
    schemes_tracked: int
    total_documents_ready: int
    total_documents: int
    total_tasks_completed: int
    total_tasks: int
    overall_progress: int
    schemes: List[SchemeReadiness]
