from pydantic import BaseModel
from typing import List, Optional
from .scheme import SchemeResponse


class DashboardStats(BaseModel):
    schemes_tracked: int
    documents_ready: int
    documents_missing: int
    preparation_progress: int


class DashboardResponse(BaseModel):
    stats: DashboardStats
    recommended_schemes: List[SchemeResponse]
    tracked_schemes: List[SchemeResponse]
    user_name: str
    user_state: str
