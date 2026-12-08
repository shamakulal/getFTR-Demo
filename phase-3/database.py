
import sqlite3
from pathlib import Path

DATABASE_PATH = Path(__file__).resolve().parent / "articles.db"


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS articles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            doi TEXT UNIQUE NOT NULL,
            title TEXT NOT NULL,
            publisher TEXT NOT NULL,
            journal TEXT NOT NULL,
            publication_year INTEGER NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def create_article(article):
    connection = get_connection()

    cursor = connection.execute("""
        INSERT INTO articles
        (doi, title, publisher, journal, publication_year)
        VALUES (?, ?, ?, ?, ?)
    """, (
        article["doi"],
        article["title"],
        article["publisher"],
        article["journal"],
        article["publication_year"]
    ))

    connection.commit()

    article_id = cursor.lastrowid

    result = connection.execute(
        "SELECT * FROM articles WHERE id = ?",
        (article_id,)
    ).fetchone()

    connection.close()

    return dict(result)


def get_all_articles():
    connection = get_connection()

    rows = connection.execute(
        "SELECT * FROM articles ORDER BY id"
    ).fetchall()

    connection.close()

    return [dict(row) for row in rows]


def get_article_by_doi(doi):
    connection = get_connection()

    row = connection.execute(
        "SELECT * FROM articles WHERE doi = ?",
        (doi,)
    ).fetchone()

    connection.close()

    return dict(row) if row else None
