"""
Request logging middleware.
"""

import logging
import time
from fastapi import FastAPI
from starlette.middleware.base import BaseHTTPMiddleware

logger = logging.getLogger(__name__)


class LoggingMiddleware(BaseHTTPMiddleware):
    """Log request method, path, status, and duration."""

    async def dispatch(self, request, call_next):
        start_time = time.time()
        response = await call_next(request)
        process_time = time.time() - start_time
        logger.info(
            f"{request.method} {request.url.path} - {response.status_code} - {process_time:.4f}s"
        )
        return response


def setup_logging_middleware(app: FastAPI):
    """
    Add logging middleware to the application.

    Args:
        app: FastAPI application instance.
    """
    app.add_middleware(LoggingMiddleware)