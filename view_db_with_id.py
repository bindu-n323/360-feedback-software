import sqlite3

DB_PATH = "data/news.db"

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

cur.execute("SELECT id, language, title, sentiment FROM news ORDER BY id DESC LIMIT 50")
rows = cur.fetchall()

for r in rows:
    print(r)

conn.close()
