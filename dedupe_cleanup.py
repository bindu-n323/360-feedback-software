import sqlite3

DB_PATH = "data/news.db"

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

print("🧹 Removing duplicates (keeping the latest for each language + title)...")

# Delete all but the latest row per (language, title)
cur.execute("""
DELETE FROM news
WHERE id NOT IN (
    SELECT MAX(id)
    FROM news
    GROUP BY language, title
);
""")

conn.commit()
conn.close()

print("✅ Duplicate cleanup done!")
