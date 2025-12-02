import sqlite3
conn = sqlite3.connect("data/news.db")
cur = conn.cursor()
cur.execute("ALTER TABLE news ADD COLUMN language TEXT")
conn.commit()
conn.close()
print("✅ Added 'language' column to news table.")
