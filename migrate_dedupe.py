# migrate_dedupe.py
import sqlite3
conn = sqlite3.connect("data/news.db")
cur = conn.cursor()
cur.execute("""
CREATE UNIQUE INDEX IF NOT EXISTS idx_news_lang_title
ON news(language, title);
""")
conn.commit()
conn.close()
print("✅ Unique index on (language, title) created.")
