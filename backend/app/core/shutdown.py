"""
Shutdown procedures.
"""

import logging
from app.core.database import engine

logger = logging.getLogger(__name__)


async def shutdown():
    """Execute shutdown tasks."""
    logger.info("Shutting down CodaReach...")

    # Dispose database engine
    engine.dispose()

    logger.info("Shutdown complete")