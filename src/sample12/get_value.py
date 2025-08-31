import logging
from redis.cluster import ClusterNode, LoadBalancingStrategy, RedisCluster
from ..logger import init_logging

init_logging()
logger = logging.getLogger("sample12")


if __name__ == "__main__":
    # Redis Cluster 接続
    startup_nodes = [
        ClusterNode("redis1-cluster", 6379),
        ClusterNode("redis2-cluster", 6379),
        ClusterNode("redis3-cluster", 6379),
    ]
    rc = RedisCluster(
        startup_nodes=startup_nodes,
        load_balancing_strategy=LoadBalancingStrategy.RANDOM_REPLICA,
        decode_responses=True,
    )

    # 読み込み
    logger.debug(rc.get("user:1001"))  # Alice
    logger.debug(rc.get("user:1002"))  # Bob
