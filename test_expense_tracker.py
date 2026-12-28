"""Automated tests for the Expense Tracker."""

import tempfile
import unittest
from pathlib import Path

from expense_tracker import (
    add_expense,
    calculate_total,
    category_totals,
    load_expenses,
    save_expenses,
    validate_amount,
)


class ExpenseTrackerTests(unittest.TestCase):
    def setUp(self):
        self.expenses = [
            {"category": "Food", "amount": 50000},
            {"category": "Travel", "amount": 30000},
            {"category": "Food", "amount": 20000},
        ]

    def test_category_total(self):
        self.assertEqual(calculate_total(self.expenses, "Food"), 70000)

    def test_category_totals(self):
        self.assertEqual(
            category_totals(self.expenses),
            {"Food": 70000, "Travel": 30000},
        )

    def test_valid_and_invalid_amounts(self):
        self.assertTrue(validate_amount(100))
        self.assertFalse(validate_amount(0))
        self.assertFalse(validate_amount(-1))
        self.assertFalse(validate_amount(None))

    def test_add_expense_rejects_invalid_amount(self):
        with self.assertRaises(ValueError):
            add_expense(self.expenses, "Food", 0)

    def test_save_and_reopen(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "expenses.json"
            save_expenses(self.expenses, path)
            restored = load_expenses(path)
            self.assertEqual(restored, self.expenses)


if __name__ == "__main__":
    unittest.main()
