import uuid

from ..db import db


def create_user_table():
    with db() as (conn, cursor):
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS user (
                id TEXT PRIMARY KEY,
                name TEXT
            )
            """
        )
        conn.commit()


def create_user(name: str) -> str:
    with db() as (conn, cursor):
        id = uuid.uuid4().hex
        cursor.execute("INSERT INTO user (id, name) VALUES (?, ?)", (id, name))
        conn.commit()
    return id


def fetch_from_database(id: str) -> dict | None:
    with db() as (conn, cursor):
        cursor.execute("SELECT id, name FROM user WHERE id = ?", (id,))
        result = cursor.fetchone()
    if not result:
        return None
    return {
        "id": result[0],
        "name": result[1],
    }
