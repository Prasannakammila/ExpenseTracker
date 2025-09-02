import csv
from datetime import datetime

FILE_NAME = "expenses.csv"

# Function to add expense
def add_expense(name, amount, category):
    date = datetime.now().strftime("%Y-%m-%d")
    # Remove commas from amount if user enters
    amount = amount.replace(",", "")
    with open(FILE_NAME, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, name, amount, category])
    print("✅ Expense Added Successfully!")

# Function to view all expenses
def view_expenses():
    try:
        with open(FILE_NAME, mode="r") as file:
            reader = csv.reader(file)
            print("\n📌 Your Expenses:")
            for row in reader:
                print(row)
    except FileNotFoundError:
        print("No expenses found yet!")

# Function to calculate total expenses
def total_expenses():
    total = 0
    try:
        with open(FILE_NAME, mode="r") as file:
            reader = csv.reader(file)
            for row in reader:
                # Remove commas before converting to float
                total += float(row[2].replace(",", ""))
        print(f"\n💰 Total Expenses: {total}")
    except FileNotFoundError:
        print("No expenses found yet!")

# Simple Menu
while True:
    print("\n--- Expense Tracker ---")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. View Total")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Expense Name: ")
        amount = input("Amount: ")
        category = input("Category (Food/Travel/Shopping/etc): ")
        add_expense(name, amount, category)

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_expenses()

    elif choice == "4":
        print("Goodbye 👋")
        break

    else:
        print("Invalid choice! Try again.")
