from datetime import datetime
import logging
import redis

from ..logger import init_logging

init_logging()
logger = logging.getLogger("sample03")

r = redis.Redis(host="redis-standalone", port=6379, db=0)


def increment_page_view(page_id):
    key = f"page_views:{page_id}"
    return r.incr(key)


if __name__ == "__main__":
    page_id = "sample03_page_id"
    result = increment_page_view(page_id)
    logger.debug(
        "incremented count",
        extra={"pv": result},
    )
