import json
import logging

import redis
from ..logger import init_logging

init_logging()
logger = logging.getLogger("sample05")

r = redis.Redis(host="redis-standalone", port=6379, db=0)


# Subscriber
def message_handler(message):
    data = json.loads(message["data"])
    logger.debug("Received message", extra={"data": data})


if __name__ == "__main__":
    channel = "sample05"
    pubsub = r.pubsub()
    pubsub.subscribe(channel)

    logger.info("To end this program, press `Ctrl + C`.")
    for message in pubsub.listen():
        if message["type"] == "message":
            message_handler(message)
