import csv
from datetime import datetime
FILE_NAME = "expenses.csv"

def add_expenses():
    while True:
        date=datetime.now().strftime("%d-%m-%Y")
        category=input("Mention category(like food,travel,rent etc: ")
        description=input("Mention description")
        while True:
            try:
                amount=float(input("Mention the amount"))
                break
            except ValueError:
                print("please write only numbers,try again")
                
        with open(FILE_NAME,"a",newline="") as file:
            writer=csv.writer(file)
            writer.writerow([date, category, description, amount])

        choice = input("Do you want add another expense(y/n): ")
        if choice != "y":
            print("stoping expenses entry")
            break
def view_expenses():
    try:
        with open(FILE_NAME , "r") as file:
            reader= csv.reader(file)
            print("\nDate | Category | Description | Amount")
            print("_"*50)
            for row in reader:
                print(" | ".join(row))
    except FileNotFoundError:
         print("no expense found")
def Total_expenses():
    total=0
    try:
        with open(FILE_NAME , "r") as file:
            reader =  csv.reader(file)
            for row in reader:
                total+=float(row[3])
            print("\nTotal_expenses: ",total)
    except FileNotFoundError:
        print("No expenses found!")         
def category_wise():
    summary={}
    try:
        with open(FILE_NAME,"r") as file:
             reader= csv.reader(file)
             for row in reader:
                 category=row[1]
                 amount=float(row[3])
                 summary[category]=summary.get(category,0)+ amount   
             print("\nCategory-wise Expense:")
             for k ,v in summary.items():
                 print(f"{k}:{v}")
    except  FileNotFoundError:
        print("No expenses found!")        
def menu():
    while True:
        print("\n--- Expense Tracker ---")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expense")
        print("4. Category-wise Summary")
        print("5. Exit")
        choice=input("choose from option")
        if choice=="1":
            add_expenses()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_expense()
        elif choice == "4":
            category_wise()
        elif choice == "5":
            print("Exit")
            break
        else:
            print(" Invalid choice")
         