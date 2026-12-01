"""Benefit Readiness Engine — deterministic preparation progress calculator.

This is a preparation engine, NOT an eligibility/approval engine.
It calculates how much of the application preparation a user has completed.
"""

from __future__ import annotations

from typing import List, Optional

from sqlalchemy.orm import Session

from app.core.exceptions import NotFoundException
from app.models.document import UserDocument
from app.models.preparation_task import PreparationTask
from app.models.scheme import Scheme
from app.models.tracked_scheme import TrackedScheme
from app.schemas.readiness import OverallReadiness, ReadinessItem, SchemeReadiness

DISCLAIMER = (
    "Preparation progress indicates how much of your application preparation is "
    "complete. It does not determine eligibility or guarantee approval."
)

# Weighting: documents contribute 40%, tasks contribute 60%
DOC_WEIGHT = 40
TASK_WEIGHT = 60


def get_scheme_readiness(
    db: Session, user_id: str, scheme_id: str
) -> SchemeReadiness:
    """Calculate preparation readiness for a single tracked scheme."""
    # Verify scheme exists and is tracked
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

    return _calculate_scheme_readiness(db, user_id, scheme)


def get_overall_readiness(db: Session, user_id: str) -> OverallReadiness:
    """Calculate preparation readiness across all tracked schemes."""
    tracked_entries = (
        db.query(TrackedScheme)
        .filter(TrackedScheme.user_id == user_id)
        .all()
    )

    scheme_ids = [t.scheme_id for t in tracked_entries]
    schemes = db.query(Scheme).filter(Scheme.id.in_(scheme_ids)).all() if scheme_ids else []

    scheme_readiness_list: List[SchemeReadiness] = []
    total_docs_ready = 0
    total_docs = 0
    total_tasks_completed = 0
    total_tasks = 0

    for scheme in schemes:
        sr = _calculate_scheme_readiness(db, user_id, scheme)
        scheme_readiness_list.append(sr)
        total_docs_ready += sr.documents_ready
        total_docs += sr.documents_total
        total_tasks_completed += sr.tasks_completed
        total_tasks += sr.tasks_total

    # Overall weighted progress
    doc_ratio = total_docs_ready / total_docs if total_docs > 0 else 0
    task_ratio = total_tasks_completed / total_tasks if total_tasks > 0 else 0
    overall_progress = round(doc_ratio * DOC_WEIGHT + task_ratio * TASK_WEIGHT)

    return OverallReadiness(
        schemes_tracked=len(scheme_readiness_list),
        total_documents_ready=total_docs_ready,
        total_documents=total_docs,
        total_tasks_completed=total_tasks_completed,
        total_tasks=total_tasks,
        overall_progress=overall_progress,
        schemes=scheme_readiness_list,
    )


def _calculate_scheme_readiness(
    db: Session, user_id: str, scheme: Scheme
) -> SchemeReadiness:
    """Calculate readiness for a single scheme. Deterministic algorithm."""
    required_docs = scheme.documents_required or []
    doc_type_ids = [d["id"] for d in required_docs]

    # Get user's document statuses for this scheme's requirements
    user_docs = (
        db.query(UserDocument)
        .filter(
            UserDocument.user_id == user_id,
            UserDocument.document_type_id.in_(doc_type_ids),
        )
        .all()
        if doc_type_ids
        else []
    )
    user_doc_map = {d.document_type_id: d for d in user_docs}

    # Get preparation tasks for this scheme
    tasks = (
        db.query(PreparationTask)
        .filter(
            PreparationTask.user_id == user_id,
            PreparationTask.scheme_id == scheme.id,
        )
        .order_by(PreparationTask.step_order)
        .all()
    )

    # Count document readiness
    documents_ready = 0
    documents_total = len(required_docs)
    items: List[ReadinessItem] = []

    for doc_info in required_docs:
        user_doc = user_doc_map.get(doc_info["id"])
        if user_doc and user_doc.status == "ready":
            doc_status = "completed"
            documents_ready += 1
        elif user_doc and user_doc.status == "verify":
            doc_status = "pending_verification"
        else:
            doc_status = "missing"

        items.append(
            ReadinessItem(
                item_name=doc_info["name"],
                item_type="document",
                status=doc_status,
                category="documents",
            )
        )

    # Count task completion
    tasks_completed = sum(1 for t in tasks if t.is_completed)
    tasks_total = len(tasks)

    for task in tasks:
        items.append(
            ReadinessItem(
                item_name=task.task_title,
                item_type="task",
                status="completed" if task.is_completed else "missing",
                category=task.task_category or "preparation",
            )
        )

    # Calculate weighted progress (avoid double counting)
    doc_ratio = documents_ready / documents_total if documents_total > 0 else 1.0
    task_ratio = tasks_completed / tasks_total if tasks_total > 0 else 1.0

    # If no docs AND no tasks, progress is 0
    if documents_total == 0 and tasks_total == 0:
        preparation_progress = 0
    elif documents_total == 0:
        preparation_progress = round(task_ratio * 100)
    elif tasks_total == 0:
        preparation_progress = round(doc_ratio * 100)
    else:
        preparation_progress = round(doc_ratio * DOC_WEIGHT + task_ratio * TASK_WEIGHT)

    # Determine next action
    next_action: Optional[str] = None
    for item in items:
        if item.status != "completed":
            if item.item_type == "document":
                next_action = f"Prepare your {item.item_name}"
            else:
                next_action = item.item_name
            break

    if not next_action and preparation_progress >= 100:
        next_action = "Review the official portal when you are ready."

    return SchemeReadiness(
        scheme_id=scheme.id,
        scheme_name=scheme.name,
        category=scheme.category,
        scope=scheme.scope,
        preparation_progress=preparation_progress,
        documents_ready=documents_ready,
        documents_total=documents_total,
        tasks_completed=tasks_completed,
        tasks_total=tasks_total,
        items=items,
        next_action=next_action,
        disclaimer=DISCLAIMER,
    )
