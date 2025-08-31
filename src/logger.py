import logging
import sys
import time

from pythonjsonlogger import jsonlogger


class UTCMillisecondJsonFormatter(jsonlogger.JsonFormatter):
    """JSON formatter that emits ISO‑8601 timestamps with milliseconds in UTC."""

    def formatTime(self, record: logging.LogRecord, datefmt=None):
        # Use UTC and keep milliseconds
        ct = self.converter(record.created)
        t = time.strftime("%Y-%m-%dT%H:%M:%S", ct)
        return f"{t}.{int(record.msecs):03d}Z"


def init_logging() -> None:
    """Configure the root logger for JSON output to stdout."""
    logging.Formatter.converter = time.gmtime
    logger = logging.getLogger()
    logger.setLevel(logging.DEBUG)

    # Output logs to stdout
    stdout_handler = logging.StreamHandler(sys.stdout)
    formatter = UTCMillisecondJsonFormatter(
        fmt="%(asctime)s %(name)s %(levelname)s %(message)s",
    )
    stdout_handler.setFormatter(formatter)
    logger.addHandler(stdout_handler)
