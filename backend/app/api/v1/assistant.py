"""Voice assistant chat endpoint."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import get_current_user
from app.schemas.assistant import AssistantRequest, AssistantResponse
from app.services import assistant_service

router = APIRouter(prefix="/assistant", tags=["Assistant"])


@router.post("/chat", response_model=AssistantResponse)
def chat(
    request: AssistantRequest,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return assistant_service.process_message(db, current_user.id, request)
