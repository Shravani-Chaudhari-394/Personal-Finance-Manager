from collections import defaultdict

def category_summary(expenses):
    summary = defaultdict(float)
    for e in expenses:
        summary[e.category] += e.amount
    return summary

def monthly_report(expenses, month):
    return [e for e in expenses if e.date.startswith(month)]

def expense_statistics(expenses):
    total = sum(e.amount for e in expenses)
    avg = total / len(expenses) if expenses else 0
    highest_category = max(category_summary(expenses), key=category_summary(expenses).get, default="None")
    return total, avg, highest_category