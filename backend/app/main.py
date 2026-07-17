"""
CodaReach main FastAPI application.
"""

from fastapi import FastAPI
from app.config import get_settings
from app.lifespan import lifespan
from app.middleware.cors import setup_cors
from app.middleware.logging import setup_logging_middleware
from app.middleware.exception_handler import setup_exception_handlers


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""
    settings = get_settings()
    app = FastAPI(
        title="CodaReach",
        version="1.0.0",
        lifespan=lifespan,
        docs_url="/api/docs",
        redoc_url="/api/redoc",
        openapi_url="/api/openapi.json",
    )

    # Setup middleware
    setup_cors(app)
    setup_logging_middleware(app)
    setup_exception_handlers(app)

    # Health endpoints
    @app.get("/", tags=["health"])
    async def health_check():
        """Root health check."""
        return {"project": "CodaReach", "status": "running"}

    @app.get("/health", tags=["health"])
    async def health():
        """Health check endpoint."""
        return {"project": "CodaReach", "status": "running"}

    return app


app = create_app()