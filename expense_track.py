"""
Student Expense Tracker
A command-line Python tool to track daily expenses, view totals,
find the highest spending category, and manage a monthly budget.
Built for Retrod Travel Tech Hackathon - Student Expense Tracker Challenge.
"""

import sys
from datetime import datetime

# Ensure rupee symbol prints correctly even on Windows terminals
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

CATEGORIES = ["food", "travel", "recharge", "other"]

expenses = []          # list of dicts: {date, amount, category}
budget = None          # monthly budget (float) or None


def is_valid_date(date_str):
    """Check if date string matches YYYY-MM-DD format."""
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def add_expense(date, amount, category, silent=False):
    """Validate and add a new expense entry. Returns True on success."""
    date = date.strip()
    category = category.strip().lower()

    if not is_valid_date(date):
        if not silent:
            print("Invalid date format. Use YYYY-MM-DD.")
        return False

    if category not in CATEGORIES:
        if not silent:
            print(f"Invalid category. Choose from: {CATEGORIES}")
        return False

    try:
        amount = float(amount)
    except (TypeError, ValueError):
        if not silent:
            print("Amount must be a number.")
        return False

    if amount <= 0 or amount == float("inf") or amount != amount:  # nan check
        if not silent:
            print("Amount must be a positive, finite number.")
        return False

    expenses.append({"date": date, "amount": round(amount, 2), "category": category})
    if not silent:
        print(f"Added: {date} | Rs.{amount:.2f} | {category}")
    check_budget()
    return True


def view_expenses():
    """Print all expenses in a neatly aligned table."""
    if not expenses:
        print("No expenses yet. Add one first!")
        return

    print(f"\n{'No.':<4}{'Date':<12}{'Category':<12}{'Amount (Rs.)':>12}")
    print("-" * 40)
    for i, e in enumerate(expenses, 1):
        print(f"{i:<4}{e['date']:<12}{e['category']:<12}{e['amount']:>12.2f}")
    print("-" * 40)


def total_spent():
    """Return the sum of all recorded expenses."""
    return round(sum(e["amount"] for e in expenses), 2)


def category_totals():
    """Return a dict of total spend per category."""
    totals = {}
    for e in expenses:
        totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]
    return {k: round(v, 2) for k, v in totals.items()}


def highest_category():
    """Return (category, totals_dict) of highest spending category, or None."""
    if not expenses:
        return None
    totals = category_totals()
    top = max(totals, key=totals.get)
    return top, totals


def check_budget():
    """Print a two-tier warning if spending nears or exceeds the budget."""
    if budget is None:
        return
    total = total_spent()
    percent = (total / budget) * 100
    if total > budget:
        print(f"BUDGET EXCEEDED! Spent Rs.{total:.2f} of Rs.{budget:.2f} ({percent:.1f}%)")
    elif percent >= 80:
        print(f"Warning: {percent:.1f}% of budget used (Rs.{total:.2f}/Rs.{budget:.2f})")


def set_budget(value):
    """Validate and set the global monthly budget."""
    global budget
    try:
        value = float(value)
    except (TypeError, ValueError):
        print("Invalid input. Enter a number.")
        return
    if value <= 0:
        print("Budget must be a positive number.")
        return
    budget = value
    print(f"Budget set to Rs.{budget:.2f}")
    check_budget()


def load_sample_data():
    """Preload sample expenses so reviewers see output instantly."""
    add_expense("2026-07-01", 150, "food", silent=True)
    add_expense("2026-07-03", 500, "travel", silent=True)
    add_expense("2026-07-05", 199, "recharge", silent=True)
    add_expense("2026-07-06", 80, "food", silent=True)


def print_menu():
    print("\n===== Student Expense Tracker =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Spent")
    print("4. Highest Spending Category")
    print("5. Set Monthly Budget")
    print("6. Category-wise Breakdown")
    print("7. Exit")


def main():
    load_sample_data()
    print("Sample expenses loaded. Type 2 to view them.")

    while True:
        print_menu()
        choice = input("Enter choice: ").strip()

        if choice == "1":
            date = input("Date (YYYY-MM-DD): ").strip()
            amount_str = input("Amount: ").strip()
            category = input(f"Category {CATEGORIES}: ").strip()
            add_expense(date, amount_str, category)

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            print(f"Total Spent: Rs.{total_spent():.2f}")

        elif choice == "4":
            result = highest_category()
            if result:
                cat, totals = result
                print(f"Highest spending category: {cat} (Rs.{totals[cat]:.2f})")
            else:
                print("No expenses yet.")

        elif choice == "5":
            value = input("Enter monthly budget: ").strip()
            set_budget(value)

        elif choice == "6":
            totals = category_totals()
            if not totals:
                print("No expenses yet.")
            else:
                print("\nCategory-wise Breakdown:")
                for cat, amt in sorted(totals.items(), key=lambda x: -x[1]):
                    print(f"  {cat:<10}: Rs.{amt:.2f}")

        elif choice == "7":
            print("Goodbye! Keep tracking your expenses.")
            break

        else:
            print("Invalid choice. Please enter a number from 1-7.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgram interrupted. Goodbye!")
