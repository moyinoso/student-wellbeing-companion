import sqlite3
from database import connect_db
from utils import hash_password, get_current_datetime


def register_user(full_name, email, username, password):
    try:
# try: Python should try to run this code, and if a known error happens, 
# we will handle it instead of crashing.
        conn = connect_db()
        cursor = conn.cursor()

        hashed_pw = hash_password(password)
        created_at = get_current_datetime()

        cursor.execute("""
        INSERT INTO users (full_name, email, username, password, created_at)
        VALUES (?, ?, ?, ?, ?)
        """, (full_name, email, username, hashed_pw, created_at))

        conn.commit()
        conn.close()

        return True, "Account created successfully."

    except sqlite3.IntegrityError:
        return False, "Username or email already exists."
# if someone tries to register with an existing email or username, 
# SQLite raises an IntegrityError.


def login_user(username, password):
    conn = connect_db()
    cursor = conn.cursor()

    hashed_pw = hash_password(password)
    # This converts the normal password into a safer coded version.

    cursor.execute("""
    SELECT id, full_name, email, username
    FROM users
    WHERE username = ? AND password = ?
    """, (username, hashed_pw))
# This sends the new user data into the users table.

    user = cursor.fetchone()
    conn.close()

    if user:
        return True, user
    else:
        return False, "Invalid username or password."