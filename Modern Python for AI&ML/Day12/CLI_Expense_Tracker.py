
import json
import os
from datetime import datetime

FILE_NAME = "expenses.json"


def load_expenses():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []


def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


def add_expense(expenses):
    try:
        amount = float(input("Enter amount (₹): "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Invalid amount!")
        return

    category = input("Enter category: ").strip()
    description = input("Enter description: ").strip()

    if not category:
        print("Category cannot be empty.")
        return

    expense = {
        "id": max((e["id"] for e in expenses), default=0) + 1,
        "amount": amount,
        "category": category.title(),
        "description": description,
        "date": datetime.now().strftime("%Y-%m-%d")
    }

    expenses.append(expense)
    save_expenses(expenses)

    print("Expense added successfully!")


def view_expenses(expenses):
    if not expenses:
        print("\nNo expenses recorded yet.")
        return

    print("\n" + "-" * 75)
    print(f"{'ID':<5}{'Date':<15}{'Category':<18}{'Amount':<15}{'Description'}")
    print("-" * 75)

    for expense in expenses:
        print(
            f"{expense['id']:<5}"
            f"{expense['date']:<15}"
            f"{expense['category']:<18}"
            f"₹{expense['amount']:<14.2f}"
            f"{expense['description']}"
        )

    print("-" * 75)


def total_expenses(expenses):
    total = sum(expense["amount"] for expense in expenses)
    print(f"\nTotal expenses: ₹{total:.2f}")


def filter_by_category(expenses):
    category = input("Enter category to search: ").strip().title()

    filtered = [
        expense for expense in expenses
        if expense["category"].lower() == category.lower()
    ]

    if not filtered:
        print("No expenses found in this category.")
        return

    view_expenses(filtered)
    total = sum(e["amount"] for e in filtered)
    print(f"Category total: ₹{total:.2f}")


def monthly_summary(expenses):
    month = input("Enter month (YYYY-MM): ").strip()

    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid format. Use YYYY-MM.")
        return

    filtered = [
        expense for expense in expenses
        if expense["date"].startswith(month)
    ]

    if not filtered:
        print("No expenses found for this month.")
        return

    view_expenses(filtered)
    total = sum(e["amount"] for e in filtered)
    print(f"Total for {month}: ₹{total:.2f}")


def delete_expense(expenses):
    view_expenses(expenses)

    if not expenses:
        return

    try:
        expense_id = int(input("Enter expense ID to delete: "))
    except ValueError:
        print("Invalid ID.")
        return

    for expense in expenses:
        if expense["id"] == expense_id:
            expenses.remove(expense)
            save_expenses(expenses)
            print("Expense deleted successfully!")
            return

    print("Expense ID not found.")


def main():
    expenses = load_expenses()

    while True:
        print("\n===== CLI EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View Total Expenses")
        print("4. Filter by Category")
        print("5. Monthly Summary")
        print("6. Delete Expense")
        print("7. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            total_expenses(expenses)
        elif choice == "4":
            filter_by_category(expenses)
        elif choice == "5":
            monthly_summary(expenses)
        elif choice == "6":
            delete_expense(expenses)
        elif choice == "7":
            print("Thank you for using Expense Tracker!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
