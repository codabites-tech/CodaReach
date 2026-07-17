"""
Lifespan context manager for startup/shutdown events.
"""

from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.core.startup import startup
from app.core.shutdown import shutdown


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Handle application startup and shutdown.

    Args:
        app: The FastAPI application instance.
    """
    # Startup
    await startup()
    yield
    # Shutdown
    await shutdown()