from datetime import timedelta
import json
import logging
import redis

from ..logger import init_logging
from .utils import generate_session_id

init_logging()
logger = logging.getLogger("sample02")

r = redis.Redis(host="redis-standalone", port=6379, db=0)


def create_session(user_id: str, session_data: str):
    session_id = generate_session_id()
    session_key = f"session:{session_id}"

    # セッション情報を30分のTTLで保存
    r.setex(
        session_key,
        timedelta(minutes=30),
        json.dumps(
            {
                "user_id": user_id,
                "session_data": session_data,
            }
        ),
    )

    return session_id


if __name__ == "__main__":
    session_id = create_session("sample02_user_id", "foobar")
    logger.debug("session created", extra={"session": {"session_id": session_id}})
