# src/menu.py

from src.expense import Expense
from src.file_manager import save_expense, load_expenses, create_file
from src.utils import validate_amount, validate_date
from src.reports import show_reports
import os

def menu():
    if not os.path.exists("data/expenses.csv"):
        create_file()

    while True:
        print("\n==============================")
        print("  PERSONAL FINANCE MANAGER")
        print("==============================")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Reports")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            show_reports()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")

def add_expense():
    amount = validate_amount(input("Enter amount: "))
    if amount is None:
        return

    category = input("Enter category: ")
    date = validate_date(input("Enter date (YYYY-MM-DD): "))
    if date is None:
        return

    description = input("Enter description: ")

    exp = Expense(amount, category, date, description)
    save_expense(exp)
    print("✅ Expense Added Successfully")

def view_expenses():
    expenses = load_expenses()
    if not expenses:
        print("No expenses found.")
        return

    print("\nDATE | CATEGORY | AMOUNT | DESCRIPTION")
    for e in expenses:
        print(e)