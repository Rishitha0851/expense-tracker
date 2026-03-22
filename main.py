import json

# Load expenses
def load_expenses():
    try:
        with open("expenses.json", "r") as file:
            return json.load(file)
    except:
        return []

# Save expenses
def save_expenses(expenses):
    with open("expenses.json", "w") as file:
        json.dump(expenses, file, indent=4)

# Add expense
def add_expense(expenses):
    name = input("Enter expense name: ")
    amount = float(input("Enter amount: "))
    category = input("Enter category (food/travel/etc): ")
    date = input("Enter date (YYYY-MM-DD): ")
    
    expenses.append({
        "name": name,
        "amount": amount,
        "category": category,
        "date": date
    })
    
    save_expenses(expenses)
    print("✅ Expense added!")

# View expenses
def view_expenses(expenses):
    if not expenses:
        print("No expenses found!")
        return
    
    print("\n--- Expenses ---")
    for exp in expenses:
        print(f"{exp['name']} | ₹{exp['amount']} | {exp['category']} | {exp['date']}")

# Total expense
def total_expense(expenses):
    total = sum(exp["amount"] for exp in expenses)
    print(f"\n💰 Total Expense: ₹{total}")

# Search expense
def search_expense(expenses):
    keyword = input("Enter name to search: ").lower()
    
    found = False
    for exp in expenses:
        if keyword in exp["name"].lower():
            print(f"{exp['name']} | ₹{exp['amount']} | {exp['category']} | {exp['date']}")
            found = True
    
    if not found:
        print("❌ No matching expense found!")

# Delete expense
def delete_expense(expenses):
    name = input("Enter expense name to delete: ").lower()
    
    for exp in expenses:
        if exp["name"].lower() == name:
            expenses.remove(exp)
            save_expenses(expenses)
            print("✅ Expense deleted!")
            return
    
    print("❌ Expense not found!")

# Menu
def menu():
    expenses = load_expenses()
    
    while True:
        print("\n==== Expense Tracker ====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expense")
        print("4. Search Expense")
        print("5. Delete Expense")
        print("6. Exit")
        
        choice = input("Enter choice: ")
        
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            total_expense(expenses)
        elif choice == "4":
            search_expense(expenses)
        elif choice == "5":
            delete_expense(expenses)
        elif choice == "6":
            print("Exiting...")
            break
        else:
            print("❌ Invalid choice!")

menu()