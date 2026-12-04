import json
import logging
import sys
from datetime import datetime, timezone
from typing import Any

from config.config import get_settings


class JsonFormatter(logging.Formatter):

    def format(self, record: logging.LogRecord) -> str:
        formato: dict[str, Any] = {
            "data_hora": datetime.fromtimestamp(
                record.created, tz=timezone.utc
            ).isoformat("YYYY-MM-DD HH:mm:ss"),
            "nivel": record.levelname,
            "logger": record.name,
            "mensagem": record.getMessage(),
        }

        if record.exc_info:
            formato["excecao"] = self.formatException(record.exc_info)

        return json.dumps(formato, ensure_ascii=False)


def setup_logging(environment: str, level: str | None = None) -> None:

    settings = get_settings()

    nome_nivel_log = (level or settings.LOG_LEVEL or ("DEBUG" if environment == "development" else "INFO")).upper()
    nivel_log = getattr(logging, nome_nivel_log, logging.INFO)

    handler = logging.StreamHandler(sys.stdout)

    if environment == "development":
        formato = logging.Formatter(
            fmt="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
    else:
        formato = JsonFormatter()

    handler.setFormatter(formato)

    logger_raiz = logging.getLogger()

    logger_raiz.handlers.clear()
    logger_raiz.addHandler(handler)
    logger_raiz.setLevel(nivel_log)
