# Usage

## sample11

### Redis Sentinel + Master-Replica

```sh
# run Subscriber
python -m src.sample11.set_and_get_value
# result will be following.
# {"asctime": "2025-08-31T00:44:03.236Z", "name": "sample11", "levelname": "DEBUG", "message": "2025-08-31T00:44:03.233412+00:00"}
```

`redis-sentinel1` を停止させたとしても、`redis-sentinel2` 経由で同じ結果になることを確認します。

また、`redis1-for-cluster` を停止させたとしても、`redis2-for-cluster` か `redis3-for-cluster` が Master に昇格して、引き続き値のセット・取得ができることを確認します。

```sh
# {"asctime": "2025-08-31T00:44:18.247Z", "name": "sample11", "levelname": "DEBUG", "message": "2025-08-31T00:44:18.244992+00:00"}
```

注意

`redis1-for-cluster` から Master を移管している間、下記エラーが発生する可能性があります。

* raise TimeoutError("Timeout connecting to server")
    * redis.exceptions.TimeoutError: Timeout connecting to server
* raise MasterNotFoundError(f"No master found for {service_name!r}{error_info}")
    * redis.sentinel.MasterNotFoundError: No master found for 'mycache'
