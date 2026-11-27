import sqlite3

DB_NAME = "data/search.db"


def connect():
    return sqlite3.connect(DB_NAME)


def create_tables():
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS pages(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            url TEXT UNIQUE,
            title TEXT,
            content TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_page(url, title, content):
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
        INSERT OR IGNORE INTO pages(url,title,content)
        VALUES(?,?,?)
    """, (url, title, content))

    conn.commit()
    conn.close()


def get_page_by_url(url):
    conn = connect()
    cur = conn.cursor()

    cur.execute("SELECT id,url,title,content FROM pages WHERE url = ?", (url,))

    row = cur.fetchone()

    conn.close()

    return row


def get_all_pages():
    conn = connect()
    cur = conn.cursor()

    cur.execute("SELECT id,url,title,content FROM pages")

    rows = cur.fetchall()

    conn.close()

    return rows