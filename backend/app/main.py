"""FastAPI application entry point for FormSaathi Voice."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.core.database import Base, engine
from app.core.exceptions import register_exception_handlers
from app.api.router import api_router

app = FastAPI(
    title=settings.APP_NAME,
    description="Voice-first AI-powered government scheme discovery and application-readiness platform",
    version="1.0.0",
    docs_url="/docs" if settings.DEBUG else None,
    redoc_url="/redoc" if settings.DEBUG else None,
)

# ── CORS ─────────────────────────────────────────────────────────────────
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Exception handlers ──────────────────────────────────────────────────
register_exception_handlers(app)

# ── Routers ─────────────────────────────────────────────────────────────
app.include_router(api_router)


# ── Health check ────────────────────────────────────────────────────────
@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "healthy", "app": settings.APP_NAME, "env": settings.APP_ENV}


# ── Startup ─────────────────────────────────────────────────────────────
@app.on_event("startup")
def on_startup():
    """Create tables when using SQLite for development convenience."""
    # Import models so they register with Base.metadata
    import app.models  # noqa: F401

    if settings.is_sqlite:
        Base.metadata.create_all(bind=engine)
