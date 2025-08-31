import logging
import sys
import time
import uuid

import redis
from ..logger import init_logging

init_logging()
logger = logging.getLogger("sample04")

r = redis.Redis(host="redis-standalone", port=6379, db=0)


def acquire_lock(lock_name, timeout=10):
    identifier = uuid.uuid4().hex
    end = time.time() + timeout

    while time.time() < end:
        if r.set(lock_name, identifier, nx=True, ex=timeout):
            return identifier
        time.sleep(0.001)

    return False


if __name__ == "__main__":
    if len(sys.argv) < 2:
        logger.error("Usage: python -m src.sample04.acquire_lock <lock_name>")
        sys.exit(1)

    lock_name = sys.argv[1]
    result = acquire_lock(lock_name)
    logger.debug(
        "acquired lock",
        extra={"result": result},
    )
