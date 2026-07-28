import os

import mysql.connector


def get_db():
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
