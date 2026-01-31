import csv
import os
from src.expense import Expense

FILE_PATH = "data/expenses.csv"

def initialize_file():
    os.makedirs("data", exist_ok=True)
    if not os.path.exists(FILE_PATH):
        with open(FILE_PATH, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Amount", "Category", "Date", "Description"])

def save_expense(expense):
    with open(FILE_PATH, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(expense.to_list())

def load_expenses():
    expenses = []
    with open(FILE_PATH, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            expenses.append(Expense(row["Amount"], row["Category"], row["Date"], row["Description"]))
    return expenses

def export_report(expenses, filename="reports/exported_report.csv"):
    os.makedirs("reports", exist_ok=True)
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Amount", "Category", "Date", "Description"])
        for e in expenses:
            writer.writerow(e.to_list())