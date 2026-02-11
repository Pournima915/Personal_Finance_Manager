# src/reports.py

from collections import defaultdict
from src.file_manager import load_expenses

def show_reports():
    expenses = load_expenses()
    if not expenses:
        print("No data found.")
        return

    total = sum(e.amount for e in expenses)
    avg = total / len(expenses)

    category_sum = defaultdict(float)
    for e in expenses:
        category_sum[e.category] += e.amount

    print("\n📊 REPORT")
    print("Total Expense:", total)
    print("Average Expense:", avg)

    print("\nCategory Wise Expenses:")
    for c, amt in category_sum.items():
        print(c, ":", amt)