# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 12:12:14 2026

@author: woutd
"""

"""Entry point for the budget tracker application."""
import json
import sqlite3
import sys
from pathlib import Path

from budget_tracker.cli import run
from budget_tracker.database import BudgetTracker

# Resolve paths relative to this script's folder
HERE = Path(__file__).parent
SETTINGS = HERE / "settings.json"


def load_settings():
    """Return the settings as a dictionary, or stop with a message saying what to do."""
    try:
        with open(SETTINGS, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"No {SETTINGS.name}. Copy settings.example.json to settings.json.")
        sys.exit(1)


def main():
    settings = load_settings()
    # Open the SQLite database configured in settings.json
    tracker = BudgetTracker(sqlite3.connect(HERE / settings["database"]))
    try:
        run(tracker)
    finally:
        tracker.close()


if __name__ == "__main__":
    main()