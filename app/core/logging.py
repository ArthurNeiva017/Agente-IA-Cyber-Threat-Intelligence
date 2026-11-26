import logging
from logging.handlers import RotatingFileHandler

from app.core.config import settings


def setup_logging() -> None:

    settings.logs_dir.mkdir(
        parents=True,
        exist_ok=True,
    )

    level = getattr(
        logging,
        settings.log_level.upper(),
        logging.INFO,
    )

    formatter = logging.Formatter(
        fmt=("%(asctime)s | %(levelname)s | %(name)s | %(message)s"),
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    file_handler = RotatingFileHandler(
        filename=settings.logs_dir / "agent.log",
        maxBytes=5 * 1024 * 1024,
        backupCount=5,
        encoding="utf-8",
    )

    file_handler.setFormatter(formatter)

    logger = logging.getLogger("cti_agent")

    logger.setLevel(level)
    logger.propagate = False

    if logger.handlers:
        return

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)


def get_logger(name: str) -> logging.Logger:
    return logging.getLogger(f"cti_agent.{name}")
