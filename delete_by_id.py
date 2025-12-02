import sqlite3
import re

DB_PATH = "data/news.db"

raw_input_ids = input("Enter ID(s) to delete (e.g. 5 or 3,6,9 or 10-20): ")

# Parse input: allows 5, 7, 10-15, etc.
ids_to_delete = []
parts = [p.strip() for p in raw_input_ids.split(",")]

for part in parts:
    if "-" in part:  # range handling
        start, end = part.split("-")
        ids_to_delete.extend(range(int(start), int(end) + 1))
    elif part.isdigit():  # single ID
        ids_to_delete.append(int(part))

# Remove duplicates if someone enters duplicates
ids_to_delete = list(set(ids_to_delete))

print(f"🗑 Deleting IDs: {ids_to_delete}")

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

cur.executemany("DELETE FROM news WHERE id = ?", [(i,) for i in ids_to_delete])
conn.commit()
conn.close()

print(f"✅ Deleted {len(ids_to_delete)} record(s).")
