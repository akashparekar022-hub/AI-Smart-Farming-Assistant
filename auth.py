
import sqlite3
import hashlib
import secrets
import hmac
import re

DB_NAME = "smart_farming.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def create_auth_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS farmer_accounts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            mobile TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            salt TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def hash_password(password, salt):
    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        bytes.fromhex(salt),
        600000
    ).hex()


def register_farmer(name, mobile, password):

    name = name.strip()
    mobile = mobile.strip()

    if not name:
        return False, "Enter your full name."

    if not re.fullmatch(r"[6-9]\d{9}", mobile):
        return False, "Enter a valid 10-digit Indian mobile number."

    if len(password) < 8:
        return False, "Password must contain at least 8 characters."

    conn = get_connection()
    cursor = conn.cursor()

    try:
        salt = secrets.token_hex(16)
        password_hash = hash_password(password, salt)

        cursor.execute("""
            INSERT INTO farmer_accounts
            (name, mobile, password_hash, salt)
            VALUES (?, ?, ?, ?)
        """, (name, mobile, password_hash, salt))

        conn.commit()
        return True, "Registration successful!"

    except sqlite3.IntegrityError:
        return False, "This mobile number is already registered."

    except sqlite3.Error:
        return False, "Database error. Please try again."

    finally:
        conn.close()


def login_farmer(mobile, password):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, name, password_hash, salt
        FROM farmer_accounts
        WHERE mobile = ?
    """, (mobile.strip(),))

    farmer = cursor.fetchone()
    conn.close()

    if farmer is None:
        return False, None, "Invalid mobile number or password."

    farmer_id, name, stored_hash, salt = farmer

    entered_hash = hash_password(password, salt)

    if not hmac.compare_digest(entered_hash, stored_hash):
        return False, None, "Invalid mobile number or password."

    return True, {
        "id": farmer_id,
        "name": name,
        "mobile": mobile.strip()
    }, "Login successful!"


def get_farmer_count():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM farmer_accounts")
    count = cursor.fetchone()[0]

    conn.close()
    return count


create_auth_table()
