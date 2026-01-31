from src.expense import Expense
from src.file_manager import initialize_file, save_expense, load_expenses, export_report
from src.menu import show_menu
from src.utils import validate_amount, validate_date, check_budget
from src.reports import category_summary, monthly_report, expense_statistics
import shutil
import os

def backup_data():
    shutil.copy("data/expenses.csv", "data/backup_expenses.csv")
    print("Backup created successfully")

def restore_backup():
    if os.path.exists("data/backup_expenses.csv"):
        shutil.copy("data/backup_expenses.csv", "data/expenses.csv")
        print("Backup restored successfully")
    else:
        print("No backup file found")

def search_expenses(expenses, keyword):
    return [e for e in expenses if keyword.lower() in e.category.lower() or keyword.lower() in e.description.lower()]

def main():
    initialize_file()
    budget = None

    while True:
        show_menu()
        choice = input("Enter your choice (1-10): ")
        expenses = load_expenses()

        if choice == "1":
            try:
                amount = validate_amount(input("Enter amount: "))
                category = input("Enter category: ")
                date = validate_date(input("Enter date (YYYY-MM-DD): "))
                desc = input("Enter description: ")
                save_expense(Expense(amount, category, date, desc))
                print("Expense added successfully")
            except Exception as e:
                print("Error:", e)

        elif choice == "2":
            for e in expenses:
                print(e.date, e.category, e.amount, e.description)

        elif choice == "3":
            summary = category_summary(expenses)
            for k, v in summary.items():
                print(k, ":", v)

        elif choice == "4":
            month = input("Enter month (YYYY-MM): ")
            report = monthly_report(expenses, month)
            for e in report:
                print(e.date, e.category, e.amount)

        elif choice == "5":
            keyword = input("Enter search keyword: ")
            results = search_expenses(expenses, keyword)
            for e in results:
                print(e.date, e.category, e.amount, e.description)

        elif choice == "6":
            budget = float(input("Enter monthly budget: "))
            total, avg, high = expense_statistics(expenses)
            if check_budget(total, budget):
                print("Budget exceeded!")
            else:
                print("You are within budget")

        elif choice == "7":
            export_report(expenses)
            print("Report exported to reports/exported_report.csv")

        elif choice == "8":
            backup_data()

        elif choice == "9":
            restore_backup()

        elif choice == "10":
            print("Exiting program")
            break

        else:
            print("Invalid choice")

        input("Press Enter to continue...")

if __name__ == "__main__":
    main()