import os

import mysql.connector
from flask import g, has_app_context


def _connect():
    # Credentials come from the environment so the same code runs locally and on a
    # managed host. Defaults reproduce the original local MySQL setup, so an
    # unconfigured dev machine behaves exactly as before.
    return mysql.connector.connect(
        host=os.environ.get("DB_HOST", "localhost"),
        port=int(os.environ.get("DB_PORT", 3306)),
        user=os.environ.get("DB_USER", "root"),
        password=os.environ.get("DB_PASSWORD", ""),
        database=os.environ.get("DB_NAME", "minito_db"),
    )


def get_db():
    # One connection per request, reused by every get_db() call in that request and
    # released by close_db() when the request ends. Routes previously opened a
    # connection and never closed it, which exhausts the connection cap on a hosted
    # MySQL instance after a few dozen requests.
    if not has_app_context():
        return _connect()

    if "db" not in g:
        g.db = _connect()
    return g.db


def close_db(exc=None):
    db = g.pop("db", None)
    if db is None:
        return
    try:
        # Safety net: every successful path commits explicitly, so anything still
        # uncommitted here is an aborted request. Roll it back rather than relying on
        # the server to clean up when the socket closes.
        db.rollback()
    except Exception:
        pass
    finally:
        db.close()
