# database.py
# Responsible for: storing parsed log entries in a SQLite database

import sqlite3

DB_NAME = "logs.db"

def create_table():
    """Creates the log_entries table if it doesn't already exist."""
    conn   = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS log_entries (
            id       INTEGER PRIMARY KEY AUTOINCREMENT,
            file     TEXT,
            date     TEXT,
            time     TEXT,
            level    TEXT,
            message  TEXT
        )
    """)

    conn.commit()
    conn.close()


def insert_entries(file_name, error_log, warning_log):
    """Inserts all errors and warnings from one file into the database."""
    conn   = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # Insert errors
    for entry in error_log:
        cursor.execute("""
            INSERT INTO log_entries (file, date, time, level, message)
            VALUES (?, ?, ?, ?, ?)
        """, (file_name, entry["date"], entry["time"],
              entry["level"], entry["message"]))

    # Insert warnings
    for entry in warning_log:
        cursor.execute("""
            INSERT INTO log_entries (file, date, time, level, message)
            VALUES (?, ?, ?, ?, ?)
        """, (file_name, entry["date"], entry["time"],
              entry["level"], entry["message"]))

    conn.commit()
    conn.close()


def fetch_all_entries():
    """Fetches all stored log entries from the database."""
    conn   = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT file, date, time, level, message
        FROM log_entries
        ORDER BY date, time
    """)

    rows = cursor.fetchall()
    conn.close()
    return rows


def clear_table():
    """Clears all entries — called before each fresh scan to avoid duplicates."""
    conn   = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM log_entries")
    conn.commit()
    conn.close()