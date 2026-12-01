from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


class PreparationTaskResponse(BaseModel):
    id: str
    scheme_id: str
    task_title: str
    task_description: Optional[str] = None
    task_category: str
    is_completed: bool
    step_order: int
    completed_at: Optional[datetime] = None

    model_config = {"from_attributes": True}


class PreparationTaskUpdate(BaseModel):
    is_completed: bool


class SchemePreparation(BaseModel):
    scheme_id: str
    scheme_name: str
    category: str
    tasks: List[PreparationTaskResponse]
    completed: int
    total: int
    progress: int
    next_action: Optional[str] = None


class AllPreparation(BaseModel):
    schemes: List[SchemePreparation]
    total_completed: int
    total_tasks: int
    overall_progress: int
