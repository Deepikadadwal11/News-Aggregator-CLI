
import sqlite3

DB_NAME = "news.db"


def create_table():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS news (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source TEXT,
            headline TEXT UNIQUE,
            url TEXT,
            date_added TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def save_news(news_list):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    for news in news_list:
        try:
            cursor.execute("""
                INSERT OR IGNORE INTO news (source, headline, url)
                VALUES (?, ?, ?)
            """, (
                news["source"],
                news["headline"],
                news["url"]
            ))
        except sqlite3.Error as error:
            print("Database error:", error)

    conn.commit()
    conn.close()


def get_all_news():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT source, headline, url, date_added
        FROM news
        ORDER BY date_added DESC
    """)

    records = cursor.fetchall()
    conn.close()

    return records
