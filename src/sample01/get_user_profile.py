from datetime import timedelta
import json
import logging
import sys

import redis

from ..logger import init_logging
from .utils import fetch_from_database

init_logging()
logger = logging.getLogger("sample01")

r = redis.Redis(host="redis-standalone", port=6379, db=0)


def get_user_profile(id: int):
    # キャッシュから取得を試行
    cache_key = f"user_profile:{id}"
    cached_data = r.get(cache_key)

    if cached_data:
        logger.debug("get from redis.")
        return json.loads(cached_data)

    # キャッシュにない場合はDBから取得
    logger.debug("get from db.")
    user_data = fetch_from_database(id)

    # キャッシュに保存（1時間のTTL）
    r.setex(cache_key, timedelta(hours=1), json.dumps(user_data))

    return user_data


if __name__ == "__main__":
    if len(sys.argv) < 2:
        logger.error("Usage: python -m src.sample01.fetch <id>")
        sys.exit(1)

    id = sys.argv[1]
    logger.debug(f"Received id: {id}")
    user_profile = get_user_profile(id)
    logger.debug("fetched", extra={"user": user_profile})
