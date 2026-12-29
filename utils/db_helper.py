import sqlite3
from pathlib import Path


class DatabaseHelper:

    def __init__(self):

        self.db_path = (
            Path(__file__).resolve().parents[1]
            / "database"
            / "sdet_test.db"
        )
    # Create database directory if it does not exist
        self.db_path.parent.mkdir(parents=True, exist_ok=True)

    def connect(self):

        connection = sqlite3.connect(self.db_path)

        return connection

    def create_table(self):

        connection = self.connect()
        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                username TEXT NOT NULL,
                email TEXT NOT NULL
            )
        """)

        connection.commit()
        connection.close()

    def insert_user(self, username, email):

        connection = self.connect()
        cursor = connection.cursor()

        cursor.execute(
            "INSERT INTO users (username, email) VALUES (?, ?)",
            (username, email)
        )

        connection.commit()
        connection.close()

    def update_user(self, username, new_email):

        connection = self.connect()
        cursor = connection.cursor()

        cursor.execute(
            "UPDATE users SET email = ? WHERE username = ?",
            (new_email, username)
        )

        connection.commit()
        connection.close()

    def delete_user(self, username):

        connection = self.connect()
        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM users WHERE username = ?",
            (username,)
        )

        connection.commit()
        connection.close()