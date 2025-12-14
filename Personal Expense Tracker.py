import csv
import os
import matplotlib.pyplot as plt
from datetime import datetime

FILE_NAME = "expenses.csv"
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w", newline="") as file:                
        writer = csv.writer(file)
        writer.writerow(["Date", "Category", "Amount"])

def add_expense():
    date = input("Enter date (DD-MM-YYYY): ")
    category = input("Enter category (Food, Rent, Travel, Shopping etc): ")
    amount = float(input("Enter amount: "))
    with open(FILE_NAME, "a", newline="") as file:               
        writer = csv.writer(file)
        writer.writerow([date, category, amount])
    print("✔ Expense added successfully!")

def view_all_expenses():
    print("\n------- ALL EXPENSES -------")
    with open(FILE_NAME, "r") as file:          
        reader = csv.reader(file)
        next(reader)    
        empty = True
        for row in reader:
            empty = False
            print(f"Date: {row[0]} | Category: {row[1]} | Amount: ₹{row[2]}")
        if empty:
            print("No expenses found!")

def view_monthly_total():
    month = input("Enter month number (01-12): ")
    year = input("Enter year (YYYY): ")
    total = 0
    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            d = datetime.strptime(row["Date"], "%d-%m-%Y")
            if d.month == int(month) and d.year == int(year):
                total += float(row["Amount"])
    print(f"\nTotal Expense for {month}-{year}: ₹{total}")

def show_category_pie_chart():
    totals = {}
    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            cat = row["Category"]
            amount = float(row["Amount"])
            totals[cat] = totals.get(cat, 0) + amount
    if not totals:
        print("No expenses to show category pie chart!")
        return
    labels = list(totals.keys())
    values = list(totals.values())
    plt.figure(figsize=(7,7))
    plt.pie(values, labels=labels, autopct="%1.1f%%")
    plt.title("Expenses by Category (Pie Chart)")
    plt.show()

while True:
    print("\n------ PERSONAL EXPENSE TRACKER ------")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Monthly Total ")
    print("4. Show Category Pie Chart")
    print("5. Exit")
    
    choice = input("Enter your choice: ")
    if choice == "1":
        add_expense()
    elif choice == "2":
        view_all_expenses()
    elif choice == "3":
        view_monthly_total()
    elif choice == "4":
         show_category_pie_chart()
    elif choice == "5":
        print("Thank you for using the Expense Tracker!")
        break
    else:
        print("Invalid choice! Try again.")