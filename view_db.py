import sqlite3

DB_PATH = "data/news.db"

def view_articles():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    c.execute("SELECT id, title, sentiment FROM news ORDER BY id DESC LIMIT 10")
    rows = c.fetchall()

    print("\n📰 Last 10 Saved Articles:")
    print("-" * 80)
    for row in rows:
        print(f"[{row[0]}] {row[1]} → {row[2]}")

    conn.close()

if __name__ == "__main__":
    view_articles()
