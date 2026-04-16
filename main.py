import json
import os
from datetime import datetime

FILE_NAME = "expenses.json"

#Utility Functions 

def load_expenses():
    """Load all expenses from the JSON file."""
    """ if not os.path.exists(FILE_NAME):
        return []"""
    with open(FILE_NAME, "r") as f:
        return json.load(f)

def save_expenses(expenses):
    """Save all expenses to the JSON file."""
    with open(FILE_NAME, "w") as f:
        json.dump(expenses, f, indent=4)

def generate_id(expenses):
    """Generate a unique ID for each expense."""
    if not expenses:
        return 1
    return max(exp["id"] for exp in expenses) + 1


#  Core Functions 

def add_expense():
    description = input("Enter description: ")
    amount = float(input("Enter amount: "))
    date = input("Enter date (YYYY-MM-DD, leave blank for today): ")

    if not date:
        date = datetime.today().strftime("%Y-%m-%d")

    expenses = load_expenses()
    new_expense = {
        "id": generate_id(expenses),
        "description": description,
        "amount": amount,
        "date": date
    }

    expenses.append(new_expense)
    save_expenses(expenses)
    print(" Expense added successfully!\n")


def view_expenses():
    expenses = load_expenses()
    if not expenses:
        print("No expenses found.\n")
        return

    print(f"\n{'ID':<5}{'Date':<12}{'Description':<25}{'Amount':>10}")
    print("-" * 55)
    for exp in expenses:
        print(f"{exp['id']:<5}{exp['date']:<12}{exp['description']:<25}${exp['amount']:>9.2f}")
    print()


def delete_expense():
    view_expenses()
    try:
        exp_id = int(input("Enter the ID of the expense to delete: "))
    except ValueError:
        print("Invalid input.\n")
        return

    expenses = load_expenses()
    new_expenses = [e for e in expenses if e["id"] != exp_id]

    if len(new_expenses) == len(expenses):
        print("Expense not found.\n")
        return

    save_expenses(new_expenses)
    print(" Expense deleted successfully!\n")


def update_expense():
    view_expenses()
    try:
        exp_id = int(input("Enter the ID of the expense to update: "))
    except ValueError:
        print("Invalid input.\n")
        return

    expenses = load_expenses()
    for exp in expenses:
        if exp["id"] == exp_id:
            new_desc = input(f"New description (leave blank for '{exp['description']}'): ")
            new_amt = input(f"New amount (leave blank for {exp['amount']}): ")
            new_date = input(f"New date (YYYY-MM-DD, leave blank for {exp['date']}): ")

            exp["description"] = new_desc or exp["description"]
            exp["amount"] = float(new_amt) if new_amt else exp["amount"]
            exp["date"] = new_date or exp["date"]

            save_expenses(expenses)
            print(" Expense updated successfully!\n")
            return

    print("Expense not found.\n")


def summary_all():
    expenses = load_expenses()
    if not expenses:
        print("No expenses to summarize.\n")
        return

    total = sum(exp["amount"] for exp in expenses)
    avg = total / len(expenses)
    print(f"Total expenses: ${total:.2f}")
    print(f" Average per expense: ${avg:.2f}")
    print(f" Number of expenses: {len(expenses)}\n")


def summary_month():
    month = input("Enter month (MM): ")
    current_year = datetime.today().year
    expenses = load_expenses()

    monthly_exp = [e for e in expenses if e["date"].startswith(f"{current_year}-{month.zfill(2)}")]

    if not monthly_exp:
        print("No expenses found for this month.\n")
        return

    total = sum(e["amount"] for e in monthly_exp)
    print(f"Summary for {current_year}-{month.zfill(2)}")
    print(f"Total: ${total:.2f}")
    print(f"Transactions: {len(monthly_exp)}\n")


# ---------- Main CLI Loop ----------

def main():
    while True:
        print("""
==== Expense Tracker ====
1. Add Expense
2. View All Expenses
3. Update Expense
4. Delete Expense
5. Summary (All)
6. Summary (By Month)
7. Exit
""")
        choice = input("Enter your choice (1-7): ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            update_expense()
        elif choice == "4":
            delete_expense()
        elif choice == "5":
            summary_all()
        elif choice == "6":
            summary_month()
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Try again.\n")


if __name__ == "__main__":
    main()
