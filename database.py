import sqlite3
import hashlib
import secrets

DB_NAME = "career_guidance.db"


def create_database():
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            interest TEXT,
            skill TEXT,
            work_preference TEXT,
            score INTEGER
        )
    """)

    cursor.execute("PRAGMA table_info(users)")
    columns = [row[1] for row in cursor.fetchall()]

    if "username" not in columns:
        cursor.execute("ALTER TABLE users ADD COLUMN username TEXT")

    if "password_hash" not in columns:
        cursor.execute("ALTER TABLE users ADD COLUMN password_hash TEXT")

    cursor.execute("""
        CREATE UNIQUE INDEX IF NOT EXISTS idx_users_username
        ON users(username)
    """)

    connection.commit()
    connection.close()


create_database()


def hash_password(password, salt=None):
    if salt is None:
        salt = secrets.token_hex(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        bytes.fromhex(salt),
        200000
    ).hex()

    return salt + ":" + password_hash


def register_user(name, username, password):
    name = name.strip()
    username = username.strip().lower()

    if not name or not username or not password:
        return False, "Please fill in all fields."

    if len(password) < 8:
        return False, "Password must contain at least 8 characters."

    try:
        connection = sqlite3.connect(DB_NAME)
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO users (name, username, password_hash)
            VALUES (?, ?, ?)
        """, (name, username, hash_password(password)))

        connection.commit()
        connection.close()
        return True, "Registration successful!"

    except sqlite3.IntegrityError:
        connection.close()
        return False, "Username already exists."

    except Exception:
        connection.close()
        return False, "Registration failed. Please try again."


def authenticate_user(username, password):
    username = username.strip().lower()

    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT name, password_hash
        FROM users
        WHERE username = ?
    """, (username,))

    user = cursor.fetchone()
    connection.close()

    if not user or not user[1]:
        return None

    try:
        salt, stored_hash = user[1].split(":", 1)
        entered_hash = hash_password(password, salt).split(":", 1)[1]

        if secrets.compare_digest(entered_hash, stored_hash):
            return user[0]

    except ValueError:
        pass

    return None


def save_result(name, interest, skill, work_preference, score):
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO users
        (name, interest, skill, work_preference, score)
        VALUES (?, ?, ?, ?, ?)
    """, (name, interest, skill, work_preference, score))

    connection.commit()
    connection.close()
