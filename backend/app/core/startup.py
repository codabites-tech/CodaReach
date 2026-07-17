"""
Startup procedures.
"""

import os
import logging
from app.core.database import engine

logger = logging.getLogger(__name__)


async def startup():
    """Execute startup tasks."""
    # Ensure logs directory exists
    os.makedirs("logs", exist_ok=True)

    # Setup logging (already done in lifespan, but we can ensure)
    from app.core.logger import setup_logging
    setup_logging()

    logger.info("Starting up CodaReach...")

    # Test database connection
    try:
        with engine.connect() as conn:
            logger.info("Database connection successful")
    except Exception as e:
        logger.error(f"Database connection failed: {e}")

    logger.info("Startup complete")