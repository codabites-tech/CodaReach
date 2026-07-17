"""
Application-level configuration (re-export from core).
"""

from app.core.config import settings


def get_settings():
    """Return the application settings instance."""
    return settings