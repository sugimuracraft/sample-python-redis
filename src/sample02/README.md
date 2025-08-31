# Usage

## sample02

```sh
# run sample
python -m src.sample02.create_session
# result will be following.
# {"asctime": "2025-08-23T23:22:27", "name": "sample02", "levelname": "DEBUG", "message": "session created", "session": {"session_id": "4d65f30a134849e1b5615f547b356f62"}}

# second run
python -m src.sample02.get_session 4d65f30a134849e1b5615f547b356f62
# result will be following.
# {"asctime": "2025-08-23T23:27:09", "name": "sample02", "levelname": "DEBUG", "message": "got session", "session": {"session_id": "4d65f30a134849e1b5615f547b356f62", "session_data": {"user_id": "sample02_user_id", "session_data": "foobar"}}}
# or
# {"asctime": "2025-08-23T23:27:09", "name": "sample02", "levelname": "DEBUG", "message": "got session", "session": {"session_id": "4d65f30a134849e1b5615f547b356f62", "session_data": None}}
```

1回目(30分以内)は session_data が取得できている。一方で2回目 (1回目から30分以上アクセスなし)は session_data が取得できないことがわかる。
