import logging
import sys

from pythonjsonlogger import jsonlogger


def init_logging() -> None:
    """Configure the root logger for JSON output to stdout."""
    logger = logging.getLogger()
    logger.setLevel(logging.DEBUG)

    # Output logs to stdout
    stdout_handler = logging.StreamHandler(sys.stdout)
    formatter = jsonlogger.JsonFormatter(
        fmt="%(asctime)s %(name)s %(levelname)s %(message)s",
        datefmt="%Y-%m-%dT%H:%M:%S",
    )
    stdout_handler.setFormatter(formatter)
    logger.addHandler(stdout_handler)
