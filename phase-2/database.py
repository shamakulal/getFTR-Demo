
import sqlite3

connection = sqlite3.connect("research.db")

cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS articles (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    doi TEXT UNIQUE,
    title TEXT,
    publisher TEXT,
    journal TEXT,
    article_type TEXT
)
""")

connection.commit()

cursor.execute("""
INSERT OR IGNORE INTO articles
(doi, title, publisher, journal, article_type)
VALUES (?, ?, ?, ?, ?)
""", (
    "10.1038/s41586-020-2649-2",
    "Example Research Article",
    "Example Publisher",
    "Research Journal",
    "journal-article"
))

connection.commit()

cursor.execute("SELECT * FROM articles")

for row in cursor.fetchall():
    print(row)

connection.close()