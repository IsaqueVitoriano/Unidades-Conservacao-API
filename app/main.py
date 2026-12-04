import logging

from config.config import get_settings
from config.logging_config import setup_logging

settings = get_settings()
setup_logging(environment=settings.ENVIRONMENT)

logger = logging.getLogger(__name__)