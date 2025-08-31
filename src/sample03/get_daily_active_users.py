from datetime import datetime
import logging
import redis

from ..logger import init_logging

init_logging()
logger = logging.getLogger("sample03")

r = redis.Redis(host="redis-standalone", port=6379, db=0)


def get_daily_active_users():
    today = datetime.now().strftime("%Y-%m-%d")
    key = f"dau:{today}"
    return r.pfcount(key)  # HyperLogLogを使用


if __name__ == "__main__":
    result = get_daily_active_users()
    logger.debug(
        "got dau",
        extra={"dau": result},
    )
