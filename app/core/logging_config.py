
"""Configure rotating logs for RDRS."""

from loguru import logger

from app.core.config import PROJECT_ROOT, load_config


def setup_logging() -> None:
    """Configure separate logs for important system activities."""
    settings = load_config()["logging"]
    log_dir = PROJECT_ROOT / settings["directory"]
    log_dir.mkdir(parents=True, exist_ok=True)

    logger.remove()

    log_types = {
        "system": "INFO",
        "events": "DEBUG",
        "alerts": "WARNING",
        "errors": "ERROR",
        "audit": "INFO",
    }

    for name, level in log_types.items():
        logger.add(
            str(log_dir / f"{name}.log"),
            level=level,
            rotation=settings["rotation"],
            retention=settings["retention"],
            encoding="utf-8",
            enqueue=True,
        )

    logger.add(
        lambda message: print(message, end=""),
        level="INFO",
    )
