import sqlite3
import os
from datetime import datetime

DB_PATH = os.path.join(os.path.dirname(__file__), "../data/logs.db")


def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS alerts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            persons_detected INTEGER,
            screenshot_path TEXT
        )
    """)
    conn.commit()
    conn.close()


def log_alert(persons_detected, screenshot_path=None):
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        "INSERT INTO alerts (timestamp, persons_detected, screenshot_path) VALUES (?, ?, ?)",
        (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), persons_detected, screenshot_path)
    )
    conn.commit()
    conn.close()


def get_all_alerts():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.execute("SELECT * FROM alerts ORDER BY id DESC")
    rows = cursor.fetchall()
    conn.close()
    return rows