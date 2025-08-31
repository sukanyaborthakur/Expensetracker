import csv
from datetime import datetime

# Global variables
expenses = []
budget = 0.0
FILENAME = "expenses.csv"


# Function to load expenses from CSV file
def load_expenses():
    global expenses
    try:
        with open(FILENAME, mode="r") as file:
            reader = csv.DictReader(file)
            expenses = []
            for row in reader:
                try:
                    expenses.append({
                        "date": row["date"],
                        "category": row["category"],
                        "amount": float(row["amount"]),
                        "description": row["description"]
                    })
                except ValueError:
                    print(f"Skipping invalid row: {row}")
    except FileNotFoundError:
        expenses = []
        print("No saved expenses found. Starting fresh.")


# Function to save expenses to CSV file
def save_expenses():
    with open(FILENAME, mode="w", newline="") as file:
        fieldnames = ["date", "category", "amount", "description"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(expenses)
    print("Expenses saved successfully!")


# Function to add an expense
def add_expense():
    try:
        date = input("Enter date (YYYY-MM-DD): ")
        # validate date format
        datetime.strptime(date, "%Y-%m-%d")
        category = input("Enter category (Food/Travel/Other): ").strip()
        amount = float(input("Enter amount: "))
        description = input("Enter description: ").strip()

        expense = {
            "date": date,
            "category": category,
            "amount": amount,
            "description": description
        }
        expenses.append(expense)
        print("Expense added successfully!")
    except ValueError:
        print("Invalid input. Please try again.")


# Function to view expenses
def view_expenses():
    if not expenses:
        print("No expenses to display.")
        return

    print("\n--- All Expenses ---")
    for exp in expenses:
        if exp.get("date") and exp.get("category") and exp.get("amount") and exp.get("description"):
            print(f"{exp['date']} | {exp['category']} | {exp['amount']} | {exp['description']}")
        else:
            print("Skipping incomplete expense record.")
    print("--------------------")


# Function to set budget
def set_budget():
    global budget
    try:
        budget = float(input("Enter your monthly budget: "))
        print(f"Monthly budget set to {budget}")
    except ValueError:
        print("Invalid input. Please enter a number.")


# Function to track budget
def track_budget():
    if budget == 0:
        print("Please set a budget first.")
        return

    total_spent = sum(exp["amount"] for exp in expenses)
    print(f"Total spent so far: {total_spent}")
    if total_spent > budget:
        print("⚠️ You have exceeded your budget!")
    else:
        print(f"✅ You have {budget - total_spent} left for the month.")


# Function to show menu
def menu():
    load_expenses()
    while True:
        print("\n--- Personal Expense Tracker ---")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Set/Track Budget")
        print("4. Save Expenses")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            if budget == 0:
                set_budget()
            track_budget()
        elif choice == "4":
            save_expenses()
        elif choice == "5":
            save_expenses()
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1-5.")


# Run the program
if __name__ == "__main__":
    menu()
