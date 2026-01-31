from datetime import datetime

def validate_amount(amount):
    amount = float(amount)
    if amount <= 0:
        raise ValueError("Amount must be positive")
    return amount

def validate_date(date_str):
    datetime.strptime(date_str, "%Y-%m-%d")
    return date_str

def check_budget(total, budget):
    return total > budget