import contextlib
import sqlite3


@contextlib.contextmanager
def db():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    try:
        yield conn, cursor
    finally:
        conn.close()
