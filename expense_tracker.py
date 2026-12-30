import csv
from datetime import datetime
import os

FILE_NAME = "expenses.csv"
FIELDNAMES = ["date", "category", "description", "amount"]
CATEGORIES = ["Food", "Travel", "Study", "Bills", "Fun"]


def ensure_file_exists():
    """Creates expenses.csv with the required lowercase header row if missing."""
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writeheader()


def load_expenses():
    """Reads all expenses from the CSV using DictReader and converts amount to float."""
    ensure_file_exists()
    expenses = []
    with open(FILE_NAME, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            clean_row = {
                k.strip().lower(): v.strip()
                for k, v in row.items()
                if k and v is not None
            }
            if "amount" in clean_row and clean_row["amount"]:
                clean_row["amount"] = float(clean_row["amount"])
                expenses.append(clean_row)
    return expenses


def save_expense(expense):
    """Appends a single expense dictionary to the CSV using DictWriter."""
    ensure_file_exists()
    with open(FILE_NAME, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writerow(expense)


def add_expense():
    """Prompts for date, category, description, and amount with strict validation."""
    while True:
        date_str = input(
            "Enter date (YYYY-MM-DD) or press Enter for today: "
        ).strip()
        if not date_str:
            date_str = datetime.today().strftime("%Y-%m-%d")
            break
        try:
            datetime.strptime(date_str, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date format. Please use YYYY-MM-DD.")

    print(f"Suggested categories: {', '.join(CATEGORIES)}")
    category = input("Enter category: ").strip().capitalize()
    while not category:
        category = (
            input("Category cannot be empty. Enter category: ")
            .strip()
            .capitalize()
        )

    description = input("Enter description: ").strip()

    while True:
        try:
            amount = float(input("Enter amount: "))
            if amount < 0:
                print("Amount cannot be negative. Try again.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a valid number.")

    expense = {
        "date": date_str,
        "category": category,
        "description": description,
        "amount": f"{amount:.2f}",
    }
    save_expense(expense)
    print("Expense saved successfully!\n")


def print_table(expenses):
    """Prints a formatted table of expense records."""
    if not expenses:
        print("No matching expenses found.\n")
        return

    print(
        f"\n{'Date':<12} | {'Category':<12} | {'Description':<25} | {'Amount':>10}"
    )
    print("-" * 68)
    for exp in expenses:
        print(
            f"{exp['date']:<12} | {exp['category']:<12} |"
            f" {exp['description']:<25} | {exp['amount']:>10.2f}"
        )
    print()


def view_all():
    """Loads and displays all stored expenses."""
    expenses = load_expenses()
    print_table(expenses)


def filter_expenses():
    """Filters expenses by category or by month (first 7 characters YYYY-MM)."""
    expenses = load_expenses()
    if not expenses:
        print("No expenses recorded yet.\n")
        return

    print("Filter by: 1. Category | 2. Month (YYYY-MM)")
    choice = input("Choose an option (1 or 2): ").strip()

    if choice == "1":
        cat = input("Enter category: ").strip().lower()
        filtered = [e for e in expenses if e["category"].lower() == cat]
        print_table(filtered)
    elif choice == "2":
        month = input("Enter month (YYYY-MM): ").strip()
        filtered = [e for e in expenses if e["date"][:7] == month]
        print_table(filtered)
    else:
        print("Invalid filter option.\n")


def show_summaries():
    """Displays total spending per category, grand total, and biggest single expense."""
    expenses = load_expenses()
    if not expenses:
        print("No expenses recorded yet.\n")
        return

    category_totals = {}
    grand_total = 0.0
    biggest_expense = expenses[0]

    for exp in expenses:
        cat = exp["category"]
        amt = exp["amount"]
        category_totals[cat] = category_totals.get(cat, 0.0) + amt
        grand_total += amt
        if amt > biggest_expense["amount"]:
            biggest_expense = exp

    print("\n--- Summary Statistics ---")
    print(f"{'Category':<15} | {'Total':>10}")
    print("-" * 28)
    for cat, total in category_totals.items():
        print(f"{cat:<15} | {total:>10.2f}")
    print("-" * 28)
    print(f"{'Grand Total':<15} | {grand_total:>10.2f}")
    print(
        f"\nBiggest Single Expense: {biggest_expense['description']} "
        f"({biggest_expense['category']}) - {biggest_expense['amount']:.2f} on {biggest_expense['date']}\n"
    )


def main():
    ensure_file_exists()
    while True:
        print("=== Personal Expense Tracker ===")
        print("1. Add")
        print("2. View all")
        print("3. Filter")
        print("4. Summary")
        print("5. Quit")

        choice = input("Select an option (1-5): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_all()
        elif choice == "3":
            filter_expenses()
        elif choice == "4":
            show_summaries()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.\n")


if __name__ == "__main__":
    main()