# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 12:09:17 2026

@author: woutd
"""

"""Command-line interface for the reading log."""


def run(log):
    """Run the interactive menu."""
    while True:
        print("\n1. Add a book")
        print("0. Quit")
        choice = input("Choice: ").strip()

        if choice == "1":
            title = input("Title: ").strip()
            author = input("Author: ").strip()
            pages = int(input("Pages: ").strip())
            book = log.add_book(title, author, pages)
            print(f"Added: {book}")
        elif choice == "0":
            break
        else:
            print("Unknown choice.")