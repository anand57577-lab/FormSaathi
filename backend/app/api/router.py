"""Main API router aggregating all v1 endpoints."""

from fastapi import APIRouter

from app.api.v1 import auth, schemes, tracked, documents, readiness, preparation, profile, dashboard, assistant

api_router = APIRouter(prefix="/api/v1")

api_router.include_router(auth.router)
api_router.include_router(schemes.router)
api_router.include_router(tracked.router)
api_router.include_router(documents.router)
api_router.include_router(readiness.router)
api_router.include_router(preparation.router)
api_router.include_router(profile.router)
api_router.include_router(dashboard.router)
api_router.include_router(assistant.router)
