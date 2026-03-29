import sqlite3

DB_NAME = "student_wellbeing.db"


def connect_db():
    conn = sqlite3.connect(DB_NAME)
    return conn

# conn connects to the database
# cursor is what sends SQL commands to the database

def create_tables():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        full_name TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE,
        username TEXT NOT NULL UNIQUE,
        password TEXT NOT NULL,
        created_at TEXT NOT NULL
    )
    """)
# created_at: Stores the date and time the account was created.

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS wellbeing_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        mood TEXT NOT NULL,
        stress_level INTEGER NOT NULL,
        sleep_hours REAL NOT NULL,
        energy_level INTEGER NOT NULL,
        notes TEXT,
        recommendation TEXT,
        log_date TEXT NOT NULL,
        created_at TEXT NOT NULL,
        FOREIGN KEY (user_id) REFERENCES users(id)
    )
    """)

    conn.commit()
    conn.close()