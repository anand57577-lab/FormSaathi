"""Preparation roadmap service — creates and manages per-scheme task lists."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import List, Optional
from uuid import uuid4

from sqlalchemy.orm import Session

from app.core.exceptions import NotFoundException
from app.models.preparation_task import PreparationTask
from app.models.scheme import Scheme
from app.models.tracked_scheme import TrackedScheme
from app.schemas.preparation import (
    AllPreparation,
    PreparationTaskResponse,
    SchemePreparation,
)

# Default step descriptions when scheme steps don't provide detail
_DEFAULT_DESCRIPTIONS = [
    "Understand the current purpose, benefits and conditions.",
    "Gather the example records listed in your document checklist.",
    "Confirm missing information with the relevant authority.",
    "Review each detail before continuing to an external portal.",
    "Use only the official source and keep a copy of acknowledgements.",
]

_STEP_CATEGORIES = {
    "review": "understand",
    "understand": "understand",
    "read": "understand",
    "check": "understand",
    "gather": "documents",
    "collect": "documents",
    "prepare": "documents",
    "submit": "apply",
    "apply": "apply",
    "register": "apply",
    "complete": "apply",
    "confirm": "verify",
    "verify": "verify",
    "visit": "apply",
    "contact": "verify",
    "track": "verify",
    "create": "apply",
    "compare": "understand",
}


def _categorize_step(step_title: str) -> str:
    """Guess a category from the step title."""
    lower = step_title.lower()
    for keyword, category in _STEP_CATEGORIES.items():
        if keyword in lower:
            return category
    return "preparation"


def _task_to_response(task: PreparationTask) -> PreparationTaskResponse:
    return PreparationTaskResponse(
        id=task.id,
        scheme_id=task.scheme_id,
        task_title=task.task_title,
        task_description=task.task_description,
        task_category=task.task_category or "preparation",
        is_completed=task.is_completed,
        step_order=task.step_order,
        completed_at=task.completed_at,
    )


def ensure_preparation_tasks(
    db: Session, user_id: str, scheme_id: str
) -> List[PreparationTaskResponse]:
    """Create preparation tasks from scheme steps if they don't exist."""
    scheme = db.query(Scheme).filter(Scheme.id == scheme_id).first()
    if not scheme:
        return []

    steps = scheme.application_steps or []
    existing = (
        db.query(PreparationTask)
        .filter(
            PreparationTask.user_id == user_id,
            PreparationTask.scheme_id == scheme_id,
        )
        .order_by(PreparationTask.step_order)
        .all()
    )

    if existing:
        return [_task_to_response(t) for t in existing]

    tasks = []
    for i, step in enumerate(steps):
        desc = _DEFAULT_DESCRIPTIONS[i] if i < len(_DEFAULT_DESCRIPTIONS) else "Complete this preparation item."
        task = PreparationTask(
            id=str(uuid4()),
            user_id=user_id,
            scheme_id=scheme_id,
            task_title=step,
            task_description=desc,
            task_category=_categorize_step(step),
            is_completed=False,
            step_order=i,
        )
        db.add(task)
        tasks.append(task)

    db.commit()
    for t in tasks:
        db.refresh(t)
    return [_task_to_response(t) for t in tasks]


def get_scheme_preparation(
    db: Session, user_id: str, scheme_id: str
) -> SchemePreparation:
    tracked = (
        db.query(TrackedScheme)
        .filter(TrackedScheme.user_id == user_id, TrackedScheme.scheme_id == scheme_id)
        .first()
    )
    if not tracked:
        raise NotFoundException(f"Scheme '{scheme_id}' is not tracked")

    scheme = db.query(Scheme).filter(Scheme.id == scheme_id).first()
    if not scheme:
        raise NotFoundException(f"Scheme '{scheme_id}' not found")

    tasks = ensure_preparation_tasks(db, user_id, scheme_id)
    completed = sum(1 for t in tasks if t.is_completed)
    total = len(tasks)
    progress = round((completed / total) * 100) if total > 0 else 0

    next_action: Optional[str] = None
    for t in tasks:
        if not t.is_completed:
            next_action = t.task_title
            break
    if next_action is None:
        next_action = "Review the official portal when you are ready."

    return SchemePreparation(
        scheme_id=scheme.id,
        scheme_name=scheme.name,
        category=scheme.category,
        tasks=tasks,
        completed=completed,
        total=total,
        progress=progress,
        next_action=next_action,
    )


def get_all_preparation(db: Session, user_id: str) -> AllPreparation:
    tracked_entries = (
        db.query(TrackedScheme)
        .filter(TrackedScheme.user_id == user_id)
        .all()
    )

    schemes_prep: List[SchemePreparation] = []
    total_completed = 0
    total_tasks = 0

    for entry in tracked_entries:
        try:
            sp = get_scheme_preparation(db, user_id, entry.scheme_id)
            schemes_prep.append(sp)
            total_completed += sp.completed
            total_tasks += sp.total
        except NotFoundException:
            continue

    overall_progress = round((total_completed / total_tasks) * 100) if total_tasks > 0 else 0

    return AllPreparation(
        schemes=schemes_prep,
        total_completed=total_completed,
        total_tasks=total_tasks,
        overall_progress=overall_progress,
    )


def update_task(
    db: Session, user_id: str, task_id: str, is_completed: bool
) -> PreparationTaskResponse:
    task = (
        db.query(PreparationTask)
        .filter(PreparationTask.id == task_id, PreparationTask.user_id == user_id)
        .first()
    )
    if not task:
        raise NotFoundException("Task not found")

    task.is_completed = is_completed
    task.completed_at = datetime.now(timezone.utc) if is_completed else None
    db.commit()
    db.refresh(task)
    return _task_to_response(task)
