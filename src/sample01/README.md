# Usage

## sample01

```sh
# setup db
python -m src.sample01.setup
# show result like following.
# {"asctime": "2025-08-23T13:48:13", "name": "__main__", "levelname": "DEBUG", "message": "created", "user": {"id": "f2af2901fbeb4e2283dc77c65f5ecf91", "name": "sample01"}}

# run sample
python -m src.sample01.get_user_profile f2af2901fbeb4e2283dc77c65f5ecf91
# result will be following.
# {"asctime": "2025-08-23T13:48:32", "name": "sample01", "levelname": "DEBUG", "message": "Received id: f2af2901fbeb4e2283dc77c65f5ecf91"}
# {"asctime": "2025-08-23T13:48:32", "name": "sample01", "levelname": "DEBUG", "message": "get from db."}
# {"asctime": "2025-08-23T13:48:32", "name": "sample01", "levelname": "DEBUG", "message": "fetched", "user": {"id": "f2af2901fbeb4e2283dc77c65f5ecf91", "name": "sample01"}}

# second run
python -m src.sample01.get_user_profile f2af2901fbeb4e2283dc77c65f5ecf91
# result will be following.
# {"asctime": "2025-08-23T13:48:59", "name": "sample01", "levelname": "DEBUG", "message": "Received id: f2af2901fbeb4e2283dc77c65f5ecf91"}
# {"asctime": "2025-08-23T13:48:59", "name": "sample01", "levelname": "DEBUG", "message": "get from redis."}
# {"asctime": "2025-08-23T13:48:59", "name": "sample01", "levelname": "DEBUG", "message": "fetched", "user": {"id": "f2af2901fbeb4e2283dc77c65f5ecf91", "name": "sample01"}}
```

1回目は DB から取得 (`get from db.`)しており、2回目は Redis (キャッシュ) から取得 (`get from redis.`) していることがわかる。
