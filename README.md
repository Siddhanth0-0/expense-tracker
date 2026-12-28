# Expense Tracker

A beginner-friendly Python command-line expense tracker. It records purchases as **integer cents** and reports totals by category. It also saves expenses locally so they can be reopened later.

## Requirements

- Python 3.10 or newer
- No third-party packages are required

## Files

- `expense_tracker.py` — the application
- `test_expense_tracker.py` — automated tests
- `expenses.json` — created automatically when you save your first expense

## Run the application

Open a terminal in this folder and run:

```bash
python expense_tracker.py
```

If your computer uses the Python launcher, you can use:

```bash
py expense_tracker.py
```

Choose:
1. Add expense
2. Show category totals
3. Exit

Enter amounts in cents. For example, `1250` means 12.50 in the same currency.

## Sample data and expected totals

The sample data used by the tests is:

```python
expenses = [
    {"category": "Food", "amount": 50000},
    {"category": "Travel", "amount": 30000},
    {"category": "Food", "amount": 20000}
]
```

Expected category totals:

```text
Food: 70000 cents
Travel: 30000 cents
```

## Run the tests

Run:

```bash
python -m unittest -v
```

The tests check category totals, input validation, rejection of invalid amounts, and saving then reopening the data.

## Design choice

Amounts are stored as integer cents rather than floating-point values. This avoids common decimal rounding problems when adding money.

## Limitation and next improvements

This is a local command-line program. It currently has no graphical interface, user accounts, or multi-currency support. Possible next improvements include editing and deleting expenses, date-based reports, and a graphical interface.

## Troubleshooting

If `python` is not recognised, install Python and enable the option to add Python to PATH. Then close and reopen the terminal. On Windows, try `py` instead of `python`.

The project uses local sample/test data only. Do not commit personal financial records, passwords, or API keys.
