# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 12:03:53 2026

@author: woutd
"""

"""Database layer for the budget tracker."""
from datetime import date

from budget_tracker.models import Category, CategoryNotFoundError, Entry

# SQL script that creates both tables if they do not exist yet
SCHEMA = """
CREATE TABLE IF NOT EXISTS category (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE,
    kind TEXT NOT NULL CHECK (kind IN ('income', 'expense'))
);

CREATE TABLE IF NOT EXISTS entry (
    id INTEGER PRIMARY KEY,
    category_id INTEGER NOT NULL REFERENCES category (id),
    day TEXT NOT NULL,
    amount REAL NOT NULL CHECK (amount > 0),
    description TEXT NOT NULL
);
"""


class BudgetTracker:
    """Owns a connection to a budget-tracker database."""

    def __init__(self, connection):
        # Store the SQLite connection passed from outside (file or :memory:)
        self._connection = connection
        # Enable foreign key checks (disabled by default in SQLite)
        self._connection.execute("PRAGMA foreign_keys = ON")
        # Create the tables from SCHEMA
        self._connection.executescript(SCHEMA)

    def add_category(self, name, kind):
        """Insert a category ('income' or 'expense') and return it."""
        # Check that kind is valid before touching the database
        if kind not in ("income", "expense"):
            raise ValueError("Kind must be 'income' or 'expense'.")
        # 'with self._connection:' automatically commits the INSERT
        with self._connection:
            cursor = self._connection.execute(
                "INSERT INTO category (name, kind) VALUES (?, ?)",
                (name, kind),
            )
        # Build and return a Category object using the new id from SQLite
        return Category(cursor.lastrowid, name, kind)

    def get_category(self, category_id):
        """Return the category with this id, or raise CategoryNotFoundError."""
        # Fetch one matching row as a tuple, or None if not found
        row = self._connection.execute(
            "SELECT id, name, kind FROM category WHERE id = ?",
            (category_id,),
        ).fetchone()
        if row is None:
            raise CategoryNotFoundError(f"There is no category {category_id}.")
        # Unpack the tuple into a Category object
        return Category(*row)

    def all_categories(self):
        """Return all categories, ordered by kind and name."""
        rows = self._connection.execute(
            "SELECT id, name, kind FROM category ORDER BY kind, name"
        ).fetchall()
        # Turn every database tuple into a Category object
        return [Category(*row) for row in rows]

    def add_entry(self, category_id, amount, description, day=None):
        """Record an income or expense entry and return it."""
        # Verify the category exists (raises CategoryNotFoundError if not)
        self.get_category(category_id)
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        # Default to today if no date was given, and convert to ISO text (YYYY-MM-DD)
        day = day or date.today()
        with self._connection:
            cursor = self._connection.execute(
                """
                INSERT INTO entry (category_id, day, amount, description)
                VALUES (?, ?, ?, ?)
                """,
                (category_id, day.isoformat(), amount, description),
            )
        return Entry(cursor.lastrowid, category_id, day.isoformat(), amount, description)

    def totals_by_category(self):
        """Return a list of (name, kind, total) tuples for every category."""
        # LEFT JOIN keeps categories with 0 entries; COALESCE turns NULL into 0
        return self._connection.execute(
            """
            SELECT c.name, c.kind, COALESCE(SUM(e.amount), 0)
            FROM category c
            LEFT JOIN entry e ON e.category_id = c.id
            GROUP BY c.id
            ORDER BY c.kind, c.name
            """
        ).fetchall()

    def balance(self):
        """Return (total_income, total_expense, net_balance)."""
        totals = self.totals_by_category()
        # Sum all totals per kind ('income' vs 'expense')
        income = sum(total for _, kind, total in totals if kind == "income")
        expense = sum(total for _, kind, total in totals if kind == "expense")
        return income, expense, income - expense

    def close(self):
        """Close the database connection."""
        self._connection.close()
        
        
        
        
        
        