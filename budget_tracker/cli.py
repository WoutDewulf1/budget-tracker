# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 12:09:17 2026

@author: woutd
"""

"""Command-line interface for the budget tracker."""

from budget_tracker.models import CategoryNotFoundError


def _add_category(tracker):
    """Ask the user for a new category and save it."""
    name = input("Category name: ").strip()
    kind = input("Kind (income/expense): ").strip().lower()
    try:
        # Save the category in the database and print confirmation
        category = tracker.add_category(name, kind)
        print(f"Added: {category.name} ({category.kind})")
    except ValueError as err:
        # Catch invalid kind (not 'income' or 'expense') without crashing
        print(f"Invalid input: {err}")


def _add_entry(tracker):
    """Show categories, ask for an entry, and save it."""
    categories = tracker.all_categories()
    if not categories:
        print("Add a category first.")
        return

    # Display all available categories by name
    for cat in categories:
        print(f"  - {cat.name} ({cat.kind})")

    try:
        # Ask for the name and find the matching Category object
        chosen_name = input("Category name: ").strip()
        category = None
        for cat in categories:
            if cat.name.lower() == chosen_name.lower():
                category = cat
                break

        if category is None:
            raise CategoryNotFoundError(f"There is no category '{chosen_name}'.")

        amount = float(input("Amount (€): ").strip())
        description = input("Description: ").strip()
        entry = tracker.add_entry(category.id, amount, description)
        print(f"Saved entry: €{entry.amount:.2f} ({entry.description})")
    except ValueError as err:
        # Catches non-numeric input or an amount <= 0
        print(f"Invalid input: {err}")
    except CategoryNotFoundError as err:
        # Catches a category name that does not exist
        print(err)

def _show_overview(tracker):
    """Print the total income, expenses, balance, and totals per category."""
    # Unpack the 3 values returned by balance()
    income, expense, net = tracker.balance()
    print("\n--- Overview ---")
    print(f"Total income:  €{income:.2f}")
    print(f"Total expense: €{expense:.2f}")
    print(f"Balance:       €{net:.2f}")

    totals = tracker.totals_by_category()
    if totals:
        print("\nPer category:")
        for name, kind, total in totals:
            print(f"  - {name} ({kind}): €{total:.2f}")


def run(tracker):
    """Run the interactive menu."""
    while True:
        print("\n=== Budget Tracker ===")
        print("1. Add category")
        print("2. Add income / expense")
        print("3. Show overview")
        print("0. Quit")
        choice = input("Choice: ").strip()

        if choice == "1":
            _add_category(tracker)
        elif choice == "2":
            _add_entry(tracker)
        elif choice == "3":
            _show_overview(tracker)
        elif choice == "0":
            break
        else:
            print("Unknown choice.")