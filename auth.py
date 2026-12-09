import sqlite3
from pathlib import Path

from flask_login import UserMixin
from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

from db_connection import connect, ID_COLUMN

def get_auth_connection():
    return connect()


def init_auth_db():
    conn = get_auth_connection()

    try:
        conn.execute(f"""
            CREATE TABLE IF NOT EXISTS users (
                id {ID_COLUMN},
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        conn.commit()

    finally:
        conn.close()


class User(UserMixin):

    def __init__(self, id, name, email):
        self.id = id
        self.name = name
        self.email = email


def register_user(name, email, password):

    name = name.strip()
    email = email.strip().lower()

    password_hash = generate_password_hash(password)

    conn = get_auth_connection()

    try:
        cursor = conn.execute("""
            INSERT INTO users (name, email, password_hash)
            VALUES (?, ?, ?)
            ON CONFLICT(email) DO NOTHING
        """, (name, email, password_hash))

        conn.commit()

        return cursor.rowcount > 0

    finally:
        conn.close()


def authenticate_user(email, password):

    email = email.strip().lower()

    conn = get_auth_connection()

    try:
        user = conn.execute("""
            SELECT * FROM users WHERE email = ?
        """, (email,)).fetchone()

        if user and check_password_hash(
            user["password_hash"], password
        ):
            return User(
                user["id"],
                user["name"],
                user["email"]
            )

        return None

    finally:
        conn.close()


def get_user_by_id(user_id):

    conn = get_auth_connection()

    try:
        user = conn.execute("""
            SELECT id, name, email
            FROM users
            WHERE id = ?
        """, (user_id,)).fetchone()

        if user:
            return User(
                user["id"],
                user["name"],
                user["email"]
            )

        return None

    finally:
        conn.close()