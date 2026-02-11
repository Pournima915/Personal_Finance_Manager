# src/utils.py

from datetime import datetime

def validate_amount(amount):
    try:
        return float(amount)
    except:
        print("❌ Invalid amount")
        return None

def validate_date(date):
    try:
        datetime.strptime(date, "%Y-%m-%d")
        return date
    except:
        print("❌ Invalid date format (YYYY-MM-DD)")
        return None