# Usage

## sample11

### Redis Sentinel + Master-Replica

```sh
# run Subscriber
python -m src.sample11.set_and_get_value
# result will be following.
# {"asctime": "2025-08-30T23:52:39.482Z", "name": "sample11", "levelname": "DEBUG", "message": "bar"}
```

redis-sentinel1 を停止させたとしても、redis-sentinel2 経由で同じ結果になることを確認します。
