import uuid


def generate_session_id() -> str:
    id = uuid.uuid4().hex
    return id
