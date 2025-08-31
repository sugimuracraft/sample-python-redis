# Usage

## sample05

### message_handler と send_notification

```sh
# run Subscriber
python -m src.sample05.message_handler
# result will be following.
# {"asctime": "2025-08-24T03:58:27", "name": "sample05", "levelname": "INFO", "message": "To end this program, press `Ctrl + C`."}

# run Publisher. (on other terminal)
python -m src.sample05.send_notification "Hello, World!"
# result will be following.
# {"asctime": "2025-08-24T03:58:31", "name": "sample05", "levelname": "DEBUG", "message": "published message", "pubsub": {"message": "Hello, World!"}}

# see Subscriber terminal
# {"asctime": "2025-08-24T03:58:31", "name": "sample05", "levelname": "DEBUG", "message": "Received message", "data": "Hello, World!"}
```

予め Subscriber として起動したターミナル宛に、メッセージを送信 (Publish) します。
Publisher が送ったメッセージ "Hello, World!" が Subscriber に表示されました。
