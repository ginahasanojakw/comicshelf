# === Stage 42: Журнал действий ===
# Project: ComicShelf
import logging
import os


def get_logger(name: str) -> logging.Logger:
    """Return a configured logger for the ComicShelf project."""
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)
    if not logger.handlers:
        fmt = logging.Formatter(
            "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
        stream_handler = logging.StreamHandler()
        stream_handler.setFormatter(fmt)
        logger.addHandler(stream_handler)
        env_level = os.environ.get("COMIC_SHELF_LOG_LEVEL")
        if env_level:
            logger.setLevel(getattr(logging, env_level.upper(), logging.DEBUG))
    return logger


def setup_console_logging(level: int = logging.INFO) -> None:
    """Configure a single console handler at the given level."""
    logger = logging.getLogger("comicsheff")
    logger.setLevel(level)
    logger.handlers.clear()
    fmt = logging.Formatter(
        "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    stream_handler = logging.StreamHandler()
    stream_handler.setLevel(level)
    stream_handler.setFormatter(fmt)
    logger.addHandler(stream_handler)
    logger.propagate = False


def log_event(action: str, details: dict) -> None:
    """Log a human-readable action with structured details."""
    logger = logging.getLogger("comicsheff")
    detail_parts = ["=".join(f"{key}={value}" for key, value in details.items())]
    logger.info("ACTION: %s | %s", action, "; ".join(detail_parts))


if __name__ == "__main__":
    setup_console_logging(logging.DEBUG)
    log_event("series.created", {"title": "Detectives", "series_id": "s-001"})
    log_event("issue.added", {"series_id": "s-001", "issue_number": "1", "status": "available"})
    log_event("issue.skipped", {"series_id": "s-001", "issue_number": "3", "reason": "gap"})
    logger = get_logger("comicsheff")
    logger.warning("status.updated", {"issue_number": "2", "status": "read"})
