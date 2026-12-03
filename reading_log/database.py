# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 12:03:53 2026

@author: woutd
"""

"""Database layer for the reading log."""
import sqlite3
from datetime import date

from reading_log.models import Book, BookNotFoundError

SCHEMA = """
CREATE TABLE IF NOT EXISTS book (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    pages INTEGER NOT NULL CHECK (pages > 0)
);

CREATE TABLE IF NOT EXISTS session (
    id INTEGER PRIMARY KEY,
    book_id INTEGER NOT NULL REFERENCES book (id),
    day TEXT NOT NULL,
    pages INTEGER NOT NULL CHECK (pages > 0)
);
"""


class ReadingLog:
    """Owns a connection to a reading-log database."""

    def __init__(self, connection):
        self._connection = connection
        self._connection.execute("PRAGMA foreign_keys = ON")
        self._connection.executescript(SCHEMA)

    def add_book(self, title, author, pages):
        """Insert a book and return it, with its new id."""
        with self._connection:
            cursor = self._connection.execute(
                "INSERT INTO book (title, author, pages) VALUES (?, ?, ?)",
                (title, author, pages),
            )
        return Book(cursor.lastrowid, title, author, pages)

    def get_book(self, book_id):
        """Return the book with this id, or raise BookNotFoundError."""
        row = self._connection.execute(
            "SELECT id, title, author, pages FROM book WHERE id = ?",
            (book_id,),
        ).fetchone()
        if row is None:
            raise BookNotFoundError(f"There is no book {book_id}.")
        return Book(*row)

    def log(self, book_id, pages, day=None):
        """Record that `pages` pages of a book were read on `day` (default today)."""
        self.get_book(book_id)
        day = day or date.today()
        with self._connection:
            self._connection.execute(
                "INSERT INTO session (book_id, day, pages) VALUES (?, ?, ?)",
                (book_id, day.isoformat(), pages),
            )

    def pages_read(self, book_id):
        """Return the total number of pages read in a book."""
        (total,) = self._connection.execute(
            "SELECT COALESCE(SUM(pages), 0) FROM session WHERE book_id = ?",
            (book_id,),
        ).fetchone()
        return total

    def close(self):
        """Close the connection."""
        self._connection.close()