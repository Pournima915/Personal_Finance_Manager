# src/file_manager.py

import csv
from src.expense import Expense

FILE_PATH = "data/expenses.csv"

def save_expense(expense):
    with open(FILE_PATH, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(expense.to_list())

def load_expenses():
    expenses = []
    try:
        with open(FILE_PATH, "r") as f:
            reader = csv.reader(f)
            next(reader)  # skip header
            for row in reader:
                expenses.append(Expense(row[2], row[1], row[0], row[3]))
    except FileNotFoundError:
        pass
    return expenses

def create_file():
    with open(FILE_PATH, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Date", "Category", "Amount", "Description"])