import logging
from redis.sentinel import Sentinel
from ..logger import init_logging

init_logging()
logger = logging.getLogger("sample11")


if __name__ == "__main__":
    # Sentinel 経由で接続
    sentinel = Sentinel(
        [("redis-sentinel1", 26379), ("redis-sentinel2", 26379)], socket_timeout=0.5
    )

    # masterに書き込み
    master = sentinel.master_for("mycache", socket_timeout=0.5)
    master.set("foo", "bar")

    # replicaから読み込み
    replica = sentinel.slave_for("mycache", socket_timeout=0.5)
    logger.debug(replica.get("foo").decode())  # => 'bar'
