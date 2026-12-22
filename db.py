import os

import pymysql
from flask import jsonify


def open_connection():
    connection_name = os.environ.get("CLOUD_SQL_CONNECTION_NAME", "").strip()
    options = {
        "user": os.environ["CLOUD_SQL_USERNAME"],
        "password": os.environ["CLOUD_SQL_PASSWORD"],
        "database": os.environ["CLOUD_SQL_DATABASE_NAME"],
        "cursorclass": pymysql.cursors.DictCursor,
        "charset": "utf8mb4",
        "connect_timeout": 10,
    }

    if connection_name:
        options["unix_socket"] = f"/cloudsql/{connection_name}"
    else:
        options["host"] = os.environ.get("DB_HOST", "127.0.0.1")
        options["port"] = int(os.environ.get("DB_PORT", "3306"))

    return pymysql.connect(**options)


def get_songs():
    with open_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("SELECT song_id, title, artist, genre FROM songs ORDER BY song_id")
            songs = cursor.fetchall()
    return jsonify(songs)
