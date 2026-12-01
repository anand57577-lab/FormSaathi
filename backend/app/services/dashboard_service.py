"""Dashboard aggregation service."""

from __future__ import annotations

from sqlalchemy.orm import Session

from app.core.exceptions import NotFoundException
from app.models.document import UserDocument
from app.models.preparation_task import PreparationTask
from app.models.scheme import Scheme
from app.models.tracked_scheme import TrackedScheme
from app.models.user import User
from app.schemas.dashboard import DashboardResponse, DashboardStats
from app.services.scheme_service import _scheme_to_response


def get_dashboard(db: Session, user_id: str) -> DashboardResponse:
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise NotFoundException("User not found")

    # Tracked schemes
    tracked_entries = (
        db.query(TrackedScheme).filter(TrackedScheme.user_id == user_id).all()
    )
    tracked_ids = [t.scheme_id for t in tracked_entries]
    tracked_schemes = (
        db.query(Scheme).filter(Scheme.id.in_(tracked_ids)).all() if tracked_ids else []
    )

    # Document stats
    docs = db.query(UserDocument).filter(UserDocument.user_id == user_id).all()
    docs_ready = sum(1 for d in docs if d.status == "ready")
    docs_missing = sum(1 for d in docs if d.status != "ready")

    # Preparation progress
    tasks = db.query(PreparationTask).filter(PreparationTask.user_id == user_id).all()
    tasks_done = sum(1 for t in tasks if t.is_completed)
    tasks_total = len(tasks)
    prep_progress = round((tasks_done / tasks_total) * 100) if tasks_total > 0 else 0

    # Recommended schemes: not tracked, matching user's state or Central
    recommended_query = db.query(Scheme)
    if tracked_ids:
        recommended_query = recommended_query.filter(Scheme.id.notin_(tracked_ids))
    recommended = recommended_query.filter(
        (Scheme.scope == "Central") | (Scheme.scope == user.state)
    ).limit(6).all()

    return DashboardResponse(
        stats=DashboardStats(
            schemes_tracked=len(tracked_schemes),
            documents_ready=docs_ready,
            documents_missing=docs_missing,
            preparation_progress=prep_progress,
        ),
        recommended_schemes=[_scheme_to_response(s, tracked_ids) for s in recommended],
        tracked_schemes=[_scheme_to_response(s, tracked_ids) for s in tracked_schemes],
        user_name=user.display_name,
        user_state=user.state,
    )
