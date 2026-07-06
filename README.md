# ExpenseSense - Student Expense Tracker (CLI)

A command-line Python tool to track daily expenses, view totals, find the
highest spending category, and manage a monthly budget.

Built for the Retrod Travel Tech Hackathon - Student Expense Tracker Challenge.

**Repository:** https://github.com/Mayank-Ninawe/ExpenseSense

## What This Program Does

- Add an expense with a date, amount, and category
- View all recorded expenses in a neatly aligned table
- Calculate and display total amount spent
- Identify the highest spending category
- Show a category-wise breakdown of spending, sorted highest to lowest
- Set a monthly budget and receive warnings when spending crosses it

## Tech Stack

Built using only Python's standard library (`sys`, `datetime`). No external
frameworks, no database - all data is stored in-memory using a list of
dictionaries (`expenses`) for the duration of the session.

## How to Run

```bash
python expense_track.py
```

On startup, the program preloads 4 sample expenses and displays a menu
with 7 options.

## Menu Options

1. Add Expense
2. View Expenses
3. Total Spent
4. Highest Spending Category
5. Set Monthly Budget
6. Category-wise Breakdown
7. Exit

## Input Validation

- **Date** must match the `YYYY-MM-DD` format, checked via `datetime.strptime`
- **Category** must be one of: `food`, `travel`, `recharge`, `other`
- **Amount** must be a positive, finite number (rejects zero, negative, `inf`, and `nan`)
- **Budget** must be a positive number; zero or negative values are rejected
- Program handles `KeyboardInterrupt` (Ctrl+C) and exits gracefully instead of crashing

## Budget Warning System

The program checks budget status after every expense is added and after a
budget is set:

- Prints a warning once spending reaches **80%** of the budget
- Prints a **"BUDGET EXCEEDED"** message once spending crosses the budget

## Sample Data

The following 4 expenses are pre-loaded automatically when the program starts,
so output is visible immediately via option 2 (View Expenses):

| Date | Category | Amount |
|---|---|---|
| 2026-07-01 | food | 150 |
| 2026-07-03 | travel | 500 |
| 2026-07-05 | recharge | 199 |
| 2026-07-06 | food | 80 |

## Project Structure

```text
expense_track.py   # single-file application containing all logic
README.md          # this file
```

## What I'd Improve With More Time

Add persistent storage (e.g. saving expenses to a file) so data is not lost
when the program exits, since the current version only stores expenses
in-memory for a single session.

## Author

Built by **Mayank Ninawe** for the Retrod Travel Tech Hackathon -
Student Expense Tracker Challenge.