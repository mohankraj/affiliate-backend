import sqlite3

def init_db():
    conn = sqlite3.connect("deals.db")
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS deals (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        price INTEGER,
        original_price INTEGER,
        discount INTEGER,
        image TEXT,
        link TEXT,
        date TEXT
    )
    """)

    conn.commit()
    conn.close()