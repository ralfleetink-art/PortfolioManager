import sqlite3
from pathlib import Path

DB_PATH = Path("data") / "portfolio.db"


def create_database():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            asset TEXT NOT NULL,
            transaction_type TEXT NOT NULL,
            quantity REAL NOT NULL,
            price REAL,
            fee REAL DEFAULT 0,
            note TEXT
        )
    """)

    conn.commit()
    conn.close()