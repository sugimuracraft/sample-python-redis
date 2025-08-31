# Usage

## sample03

### increment_page_view

```sh
# run sample
python -m src.sample03.increment_page_view
# result will be following.
# {"asctime": "2025-08-24T00:04:13", "name": "sample03", "levelname": "DEBUG", "message": "incremented count", "pv": 1}

# second run
python -m src.sample03.increment_page_view
# result will be following.
# {"asctime": "2025-08-24T00:04:28", "name": "sample03", "levelname": "DEBUG", "message": "incremented count", "pv": 2}
```

呼び出すたび、pv が +1 される。

### add_user_to_dau

```sh
# run sample
python -m src.sample03.add_user_to_dau
# result will be following.
# {"asctime": "2025-08-24T00:05:24", "name": "sample03", "levelname": "DEBUG", "message": "add dau", "dau": 1}

# second run
python -m src.sample03.add_user_to_dau
# result will be following.
# {"asctime": "2025-08-24T00:05:27", "name": "sample03", "levelname": "DEBUG", "message": "add dau", "dau": 0}
```

同じユーザーが同日に複数回呼び出した場合、初回のみカウントアップされる。

### get_daily_active_users

```sh
# run sample
python -m src.sample03.get_daily_active_users
# result will be following.
# {"asctime": "2025-08-24T00:06:52", "name": "sample03", "levelname": "DEBUG", "message": "got dau", "dau": 1}
```

日別の DAU を表示できた。
