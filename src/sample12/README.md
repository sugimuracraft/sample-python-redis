
# クラスター初期化コマンド
```bash
redis-cli --cluster create \
  redis1-cluster:6379 redis2-cluster:6379 redis3-cluster:6379 \
  redis4-cluster:6379 redis5-cluster:6379 redis6-cluster:6379 \
  --cluster-replicas 1
```

# クラスター初期化ログ
```
Master[0] -> Slots 0 - 5460
Master[1] -> Slots 5461 - 10922
Master[2] -> Slots 10923 - 16383
Adding replica redis5-cluster:6379 to redis1-cluster:6379
Adding replica redis6-cluster:6379 to redis2-cluster:6379
Adding replica redis4-cluster:6379 to redis3-cluster:6379
M: 195567a280743468702d35b97a1cbe518f93f85d redis1-cluster:6379
   slots:[0-5460] (5461 slots) master
M: d27b5fbe356360d52bd470d636b9ca9f32e80918 redis2-cluster:6379
   slots:[5461-10922] (5462 slots) master
M: bd88579cfe68aa5c9c6bc6ea9c56b63e3534331b redis3-cluster:6379
   slots:[10923-16383] (5461 slots) master
S: eb8082066f8d3329f827a29b3b2fabb7a9b5d073 redis4-cluster:6379
   replicates bd88579cfe68aa5c9c6bc6ea9c56b63e3534331b
S: f7723871653ee751ab1803f18ac060c33234ee1a redis5-cluster:6379
   replicates 195567a280743468702d35b97a1cbe518f93f85d
S: 3f6832b97dec32eb6b49238af30abf75cffa5b47 redis6-cluster:6379
   replicates d27b5fbe356360d52bd470d636b9ca9f32e80918
Can I set the above configuration? (type 'yes' to accept): yes
>>> Nodes configuration updated
>>> Assign a different config epoch to each node
>>> Sending CLUSTER MEET messages to join the cluster
Waiting for the cluster to join

>>> Performing Cluster Check (using node redis1-cluster:6379)
M: 195567a280743468702d35b97a1cbe518f93f85d redis1-cluster:6379
   slots:[0-5460] (5461 slots) master
   1 additional replica(s)
M: d27b5fbe356360d52bd470d636b9ca9f32e80918 172.24.0.11:6379
   slots:[5461-10922] (5462 slots) master
   1 additional replica(s)
S: f7723871653ee751ab1803f18ac060c33234ee1a 172.24.0.2:6379
   slots: (0 slots) slave
   replicates 195567a280743468702d35b97a1cbe518f93f85d
S: 3f6832b97dec32eb6b49238af30abf75cffa5b47 172.24.0.4:6379
   slots: (0 slots) slave
   replicates d27b5fbe356360d52bd470d636b9ca9f32e80918
M: bd88579cfe68aa5c9c6bc6ea9c56b63e3534331b 172.24.0.6:6379
   slots:[10923-16383] (5461 slots) master
   1 additional replica(s)
S: eb8082066f8d3329f827a29b3b2fabb7a9b5d073 172.24.0.3:6379
   slots: (0 slots) slave
   replicates bd88579cfe68aa5c9c6bc6ea9c56b63e3534331b
[OK] All nodes agree about slots configuration.
>>> Check for open slots...
>>> Check slots coverage...
[OK] All 16384 slots covered.
```

3つの　Master (redis1-cluster, redis2-cluster, redis3-cluster) とそれぞれの Master に 1つずつの Replica (redis5-cluster, redis6-cluster, redis4-cluster) の構成が自動的にセットアップされる。
また、3つの Master はそれぞれ次の Slot を担当するようになる。

* redis1-cluster: slots:[0-5460] (5461 slots)
* redis2-cluster: slots:[5461-10922] (5462 slots)
* redis3-cluster: slots:[10923-16383] (5461 slots)

# クラスター情報確認

それぞれの Redis ホストに接続して、クラスターノード情報を表示した時の例

```sh
# redis1-cluster に接続 (1つめの Master)
root@8df726fd18ad:/opt/app# redis-cli -h redis1-cluster -c
redis1-cluster:6379> cluster nodes
d27b5fbe356360d52bd470d636b9ca9f32e80918 172.24.0.11:6379@16379 master - 0 1756610131957 2 connected 5461-10922
f7723871653ee751ab1803f18ac060c33234ee1a 172.24.0.2:6379@16379 slave 195567a280743468702d35b97a1cbe518f93f85d 0 1756610132992 1 connected
3f6832b97dec32eb6b49238af30abf75cffa5b47 172.24.0.4:6379@16379 slave d27b5fbe356360d52bd470d636b9ca9f32e80918 0 1756610131000 2 connected
bd88579cfe68aa5c9c6bc6ea9c56b63e3534331b 172.24.0.6:6379@16379 master - 0 1756610133000 3 connected 10923-16383
eb8082066f8d3329f827a29b3b2fabb7a9b5d073 172.24.0.3:6379@16379 slave bd88579cfe68aa5c9c6bc6ea9c56b63e3534331b 0 1756610134029 3 connected
195567a280743468702d35b97a1cbe518f93f85d 172.24.0.7:6379@16379 myself,master - 0 0 1 connected 0-5460
redis1-cluster:6379> 
# redis2-cluster に接続 (2つめの Master)
root@8df726fd18ad:/opt/app# redis-cli -h redis2-cluster -c
redis2-cluster:6379> cluster nodes
195567a280743468702d35b97a1cbe518f93f85d 172.24.0.7:6379@16379 master - 0 1756610153550 1 connected 0-5460
bd88579cfe68aa5c9c6bc6ea9c56b63e3534331b 172.24.0.6:6379@16379 master - 0 1756610154000 3 connected 10923-16383
3f6832b97dec32eb6b49238af30abf75cffa5b47 172.24.0.4:6379@16379 slave d27b5fbe356360d52bd470d636b9ca9f32e80918 0 1756610153000 2 connected
f7723871653ee751ab1803f18ac060c33234ee1a 172.24.0.2:6379@16379 slave 195567a280743468702d35b97a1cbe518f93f85d 0 1756610154570 1 connected
d27b5fbe356360d52bd470d636b9ca9f32e80918 172.24.0.11:6379@16379 myself,master - 0 0 2 connected 5461-10922
eb8082066f8d3329f827a29b3b2fabb7a9b5d073 172.24.0.3:6379@16379 slave bd88579cfe68aa5c9c6bc6ea9c56b63e3534331b 0 1756610151000 3 connected
redis2-cluster:6379> 
# redis4-cluster に接続 (3つめの Master に対する Replica)
root@8df726fd18ad:/opt/app# redis-cli -h redis4-cluster -c
redis4-cluster:6379> cluster nodes
bd88579cfe68aa5c9c6bc6ea9c56b63e3534331b 172.24.0.6:6379@16379 master - 0 1756610172368 3 connected 10923-16383
d27b5fbe356360d52bd470d636b9ca9f32e80918 172.24.0.11:6379@16379 master - 0 1756610171000 2 connected 5461-10922
eb8082066f8d3329f827a29b3b2fabb7a9b5d073 172.24.0.3:6379@16379 myself,slave bd88579cfe68aa5c9c6bc6ea9c56b63e3534331b 0 0 3 connected
3f6832b97dec32eb6b49238af30abf75cffa5b47 172.24.0.4:6379@16379 slave d27b5fbe356360d52bd470d636b9ca9f32e80918 0 1756610173406 2 connected
195567a280743468702d35b97a1cbe518f93f85d 172.24.0.7:6379@16379 master - 0 1756610174439 1 connected 0-5460
f7723871653ee751ab1803f18ac060c33234ee1a 172.24.0.2:6379@16379 slave 195567a280743468702d35b97a1cbe518f93f85d 0 1756610171325 1 connected
```

# Usage

## sample12

### Redis Cluster

```sh
# run
python -m src.sample12.set_value
python -m src.sample12.get_value
# result will be following.
# {"asctime": "2025-08-31T06:25:46.368Z", "name": "sample12", "levelname": "DEBUG", "message": "Alice"}
# {"asctime": "2025-08-31T06:25:46.368Z", "name": "sample12", "levelname": "DEBUG", "message": "Bob"}
```
