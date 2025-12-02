import sqlite3
from datetime import datetime

DB_PATH = "data/news.db"

def create_table():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS news (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            link TEXT,
            language TEXT,
            english TEXT,
            sentiment TEXT,
            fetched_at TEXT
        )
    """)
    conn.commit()
    conn.close()


def save_article(title, link, language, english, sentiment):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
        INSERT OR IGNORE INTO news (title, link, language, english, sentiment, fetched_at)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (title, link, language, english, sentiment, datetime.now().isoformat()))
    conn.commit()
    conn.close()


def get_all_articles():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT title, english, sentiment, link, fetched_at FROM news ORDER BY id DESC")
    rows = cur.fetchall()
    conn.close()
    return rows


if __name__ == "__main__":
    create_table()
    print("Database initialized successfully.")
