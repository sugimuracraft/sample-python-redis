import json
import logging
import sys

import redis
from ..logger import init_logging

init_logging()
logger = logging.getLogger("sample05")

r = redis.Redis(host="redis-standalone", port=6379, db=0)


# Publisher
def send_notification(channel, message):
    r.publish(channel, json.dumps(message))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        logger.error("Usage: python -m src.sample05.send_notification <message>")
        sys.exit(1)

    message = sys.argv[1]
    channel = "sample05"
    result = send_notification(channel, message)
    logger.debug(
        "published message",
        extra={"pubsub": {"message": message}},
    )
