# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 12:12:14 2026

@author: woutd
"""

"""Entry point for the reading log application."""
import json
import sqlite3
import sys
from pathlib import Path

from reading_log.cli import run
from reading_log.database import ReadingLog

HERE = Path(__file__).parent
SETTINGS = HERE / "settings.json"


def load_settings():
    """Return the settings as a dictionary, or stop with a message saying what to do."""
    if not SETTINGS.exists():
        print("settings.json is missing. Copy settings.example.json to settings.json.")
        sys.exit(1)
    with open(SETTINGS, encoding="utf-8") as f:
        return json.load(f)


def main():
    settings = load_settings()
    log = ReadingLog(sqlite3.connect(HERE / settings["database"]))
    try:
        run(log)
    finally:
        log.close()


if __name__ == "__main__":
    main()