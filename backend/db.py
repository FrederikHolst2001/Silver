
import sqlite3

DB="deals.db"

def init_db():
    conn=sqlite3.connect(DB)
    conn.execute("""
    CREATE TABLE IF NOT EXISTS deals(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        price REAL,
        profit REAL,
        score REAL,
        link TEXT UNIQUE
    )
    """)
    conn.commit()
    conn.close()

def save_deal(d):
    conn=sqlite3.connect(DB)
    conn.execute("""
    INSERT OR IGNORE INTO deals(title,price,profit,score,link)
    VALUES(?,?,?,?,?)
    """,(d["title"],d["price"],d["profit"],d["score"],d["link"]))
    conn.commit()
    conn.close()

def get_deals():
    conn=sqlite3.connect(DB)
    rows=conn.execute("""
    SELECT title, profit, score, link
    FROM deals
    ORDER BY id DESC
    LIMIT 100
    """).fetchall()
    conn.close()
    return rows
