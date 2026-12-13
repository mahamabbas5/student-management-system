import os
import sqlite3

DATABASE = os.environ.get("DATABASE_PATH", "students.db")

def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def init_db():
    conn = get_db_connection()
    conn.execute(
        """CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            department TEXT NOT NULL,
            age INTEGER NOT NULL CHECK(age BETWEEN 1 AND 120)
        )"""
    )
    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
    print(f"Database initialized: {DATABASE}")
