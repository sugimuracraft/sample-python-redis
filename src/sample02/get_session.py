from datetime import timedelta
import json
import logging
import redis
import sys

from ..logger import init_logging

init_logging()
logger = logging.getLogger("sample02")

r = redis.Redis(host="redis-standalone", port=6379, db=0)


def get_session(session_id: str):
    session_key = f"session:{session_id}"
    session_data = r.get(session_key)

    if session_data:
        # アクセス時にTTLを延長
        r.expire(session_key, timedelta(minutes=30))
        return json.loads(session_data)

    return None


if __name__ == "__main__":
    if len(sys.argv) < 2:
        logger.error("Usage: python -m src.sample02.get_session <session_id>")
        sys.exit(1)

    session_id = sys.argv[1]
    session_data = get_session(session_id)
    logger.debug(
        "got session",
        extra={"session": {"session_id": session_id, "session_data": session_data}},
    )
