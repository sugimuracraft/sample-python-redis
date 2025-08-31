import logging
import sys

import redis
from ..logger import init_logging

init_logging()
logger = logging.getLogger("sample04")

r = redis.Redis(host="redis-standalone", port=6379, db=0)


def release_lock(lock_name, identifier):
    lua_script = """
    if redis.call("get", KEYS[1]) == ARGV[1] then
        return redis.call("del", KEYS[1])
    else
        return 0
    end
    """
    return r.eval(lua_script, 1, lock_name, identifier)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        logger.error(
            "Usage: python -m src.sample04.acquire_lock <lock_name> <identifier>"
        )
        sys.exit(1)

    lock_name = sys.argv[1]
    identifier = sys.argv[2]
    result = release_lock(lock_name, identifier)
    logger.debug(
        "acquired lock",
        extra={"result": result},
    )
