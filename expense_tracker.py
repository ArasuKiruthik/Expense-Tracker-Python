import csv
from datetime import datetime

def add_expense(date, category, amount, description):
    """Add a new expense entry to the CSV file."""
    with open("expenses.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])

def view_expenses():
    """Display all recorded expenses."""
    try:
        with open("expenses.csv", "r") as file:
            reader = csv.reader(file)
            print("\nExpenses Recorded:")
            for row in reader:
                print(row)
    except FileNotFoundError:
        print("No expenses recorded yet.")

if __name__ == "__main__":
    # Example usage
    add_expense(datetime.now().date(), "Food", 250, "Lunch at canteen")
    add_expense(datetime.now().date(), "Transport", 50, "Bus fare")

    print("Expenses recorded successfully!")
    view_expenses()
