import sqlite3
from datetime import datetime

DB_NAME = "elderly_data.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS mood_checkins (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                mood TEXT NOT NULL,
                note TEXT
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS health_checkins (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                systolic INTEGER,
                diastolic INTEGER,
                heart_rate INTEGER,
                weight REAL
            )
        """)

def add_mood(mood, note=""):
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO mood_checkins (created_at, mood, note) VALUES (?, ?, ?)",
            (datetime.now().strftime("%Y-%m-%d %H:%M"), mood, note)
        )

def get_moods():
    with get_connection() as conn:
        return conn.execute(
            "SELECT created_at, mood, note FROM mood_checkins ORDER BY id DESC"
        ).fetchall()

def add_health(systolic, diastolic, heart_rate, weight):
    with get_connection() as conn:
        conn.execute(
            """INSERT INTO health_checkins
               (created_at, systolic, diastolic, heart_rate, weight)
               VALUES (?, ?, ?, ?, ?)""",
            (datetime.now().strftime("%Y-%m-%d %H:%M"), systolic, diastolic, heart_rate, weight)
        )

def get_health():
    with get_connection() as conn:
        return conn.execute(
            """SELECT created_at, systolic, diastolic, heart_rate, weight
               FROM health_checkins ORDER BY id DESC"""
        ).fetchall()
