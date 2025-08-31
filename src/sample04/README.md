# Usage

## sample04

### acquire_lock と release_lock

```sh
# first run
python -m src.sample04.acquire_lock lock_name
# result will be following.
# {"asctime": "2025-08-24T01:36:09", "name": "sample04", "levelname": "DEBUG", "message": "acquired lock", "result": "01b72250030a458492764f3e3d90d5e3"}

# second run
python -m src.sample04.acquire_lock lock_name
# result will be following.
# {"asctime": "2025-08-24T01:36:19", "name": "sample04", "levelname": "DEBUG", "message": "acquired lock", "result": "cfccf45ba01446e9a4ca74d2ed56489c"}

python -m src.sample04.release_lock lock_name cfccf45ba01446e9a4ca74d2ed56489c
# result will be following.
# {"asctime": "2025-08-24T01:36:27", "name": "sample04", "levelname": "DEBUG", "message": "acquired lock", "result": 1}
```

1回目の acquire_lock の直後に 2回目の acquire_lock を実行すると、2回目の方は 10 秒待たされる (= 1回目のタイムアウト待ち) 。
release_lock で lock_name と identifier を指定して、明示的にロックを解除すると、`"result": 1` で正常にロックが解除されたことがわかる。
すでにロックが解除されているか、存在しないロックを指定するとこれが `"result": 0` になる。
