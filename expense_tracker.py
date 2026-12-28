"""A small command-line expense tracker. Amounts are stored as integer cents."""

import json
from pathlib import Path

DATA_FILE = Path("expenses.json")


def validate_amount(amount):
    """Return True when amount is a positive integer number of cents."""
    return isinstance(amount, int) and not isinstance(amount, bool) and amount > 0


def calculate_total(expenses, category):
    """Calculate the total cents spent in one category."""
    return sum(
        expense["amount"]
        for expense in expenses
        if expense["category"].casefold() == category.casefold()
    )


def category_totals(expenses):
    """Return a dictionary of category names and their total cents."""
    totals = {}
    for expense in expenses:
        category = expense["category"]
        totals[category] = totals.get(category, 0) + expense["amount"]
    return totals


def load_expenses(path=DATA_FILE):
    """Load saved expenses, or return an empty list if no file exists yet."""
    path = Path(path)
    if not path.exists():
        return []

    try:
        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, list):
            raise ValueError("Expense data must be a list.")
        for item in data:
            if (
                not isinstance(item, dict)
                or not isinstance(item.get("category"), str)
                or not item["category"].strip()
                or not validate_amount(item.get("amount"))
            ):
                raise ValueError("The expense file contains invalid data.")
        return data
    except (json.JSONDecodeError, OSError) as error:
        raise ValueError(f"Could not read expense data: {error}") from error


def save_expenses(expenses, path=DATA_FILE):
    """Save expenses as JSON."""
    path = Path(path)
    with path.open("w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=2)


def add_expense(expenses, category, amount):
    """Add one valid expense to the in-memory list."""
    if not isinstance(category, str) or not category.strip():
        raise ValueError("Category cannot be empty.")
    if not validate_amount(amount):
        raise ValueError("Amount must be a positive whole number of cents.")
    expenses.append({"category": category.strip().title(), "amount": amount})


def format_cents(amount):
    """Format integer cents as a currency-like decimal amount."""
    return f"{amount / 100:.2f}"


def main():
    expenses = load_expenses()
    print("Expense Tracker")
    print("Amounts are entered in cents (for example, 1250 = 12.50).")

    while True:
        print("\n1. Add expense")
        print("2. Show category totals")
        print("3. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            category = input("Category: ").strip()
            raw_amount = input("Amount in cents: ").strip()
            try:
                amount = int(raw_amount)
                add_expense(expenses, category, amount)
                save_expenses(expenses)
                print("Expense saved.")
            except ValueError as error:
                print(f"Invalid expense: {error}")

        elif choice == "2":
            totals = category_totals(expenses)
            if not totals:
                print("No expenses recorded yet.")
            else:
                print("\nTotals by category:")
                for category, total in sorted(totals.items()):
                    print(f"{category}: {total} cents ({format_cents(total)})")

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Please choose 1, 2, or 3.")


if __name__ == "__main__":
    main()
