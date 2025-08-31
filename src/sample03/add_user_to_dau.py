from datetime import datetime
import logging
import redis

from ..logger import init_logging

init_logging()
logger = logging.getLogger("sample03")

r = redis.Redis(host="redis-standalone", port=6379, db=0)


def add_user_to_dau(user_id):
    today = datetime.now().strftime("%Y-%m-%d")
    key = f"dau:{today}"
    return r.pfadd(key, user_id)  # HyperLogLogを使用


if __name__ == "__main__":
    user_id = "sample03-user"
    result_dau = add_user_to_dau(user_id)
    logger.debug(
        "add dau",
        extra={"dau": result_dau},
    )
