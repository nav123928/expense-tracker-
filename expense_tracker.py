from datetime import date
import json
import os

DATA_FILE = "expenses.json"


def load_expenses():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []


def save_expenses(expenses):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(expenses, f, indent=2)


def add_expense(expenses):
    title = input("Item description: ").strip()
    if not title:
        print("Description cannot be empty.")
        return

    category = input("Category (Food/Travel/Study/Other): ").strip().title() or "Other"

    try:
        amount = float(input("Amount: "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Please enter a valid number.")
        return

    entry = {
        "date": date.today().isoformat(),
        "title": title,
        "category": category,
        "amount": round(amount, 2),
    }
    expenses.append(entry)
    save_expenses(expenses)
    print(f"Saved: {title} ({category}) - {entry['amount']:.2f}")


def view_expenses(expenses, category_filter=None):
    items = (
        [e for e in expenses if e["category"].lower() == category_filter.lower()]
        if category_filter
        else expenses
    )
    if not items:
        print("No matching expenses found.")
        return

    print(f"\n{'Date':<12} {'Category':<12} {'Amount':>8}  Item")
    print("-" * 52)
    for e in items:
        print(f"{e['date']:<12} {e['category']:<12} {e['amount']:>8.2f}  {e['title']}")
    print()


def view_summary(expenses):
    if not expenses:
        print("No expenses logged yet.")
        return

    totals = {}
    grand_total = 0.0
    for e in expenses:
        cat = e["category"]
        totals[cat] = totals.get(cat, 0.0) + e["amount"]
        grand_total += e["amount"]

    print("\nSpending by Category:")
    for cat, total in sorted(totals.items()):
        print(f"  {cat:<12}: {total:.2f}")
    print(f"  {'TOTAL':<12}: {grand_total:.2f}\n")


def main():
    expenses = load_expenses()

    while True:
        print("=== Expense Tracker ===")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. View summary by category")
        print("4. Filter by category")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            view_summary(expenses)
        elif choice == "4":
            cat = input("Enter category name: ").strip()
            view_expenses(expenses, category_filter=cat)
        elif choice == "5":
            print("Goodbye! Your data is saved in expenses.json.")
            break
        else:
            print("Invalid choice. Enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
