import json

# Load expenses 
def load_expenses():
    try:
        with open("expenses.json", "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []
    
# Save expenses
def save_expense(expenses):
    with open("expenses.json", "w") as file:
        json.dump(expenses, file, indent=4)
        
# Add a new expense
def add_expense():
    amount = float(input("Enter amount: GHC"))
    category = input("Enter the category: ")
    description = input("Enter description: ")
    
    expense = {
        "Amount": amount,
        "Category": category,
        "Description": description
    }
    
    expenses = load_expenses()
    expenses.append(expense)
    save_expense(expenses)
    
    print("Expense added!")
    
# View expenses
def view_expenses():
    expenses = load_expenses()
    
    if not expenses:
        print("No expenses saved.")
        return    
    else:
        for i, exp in enumerate(expenses, start=1):
            print(f"{i}. {exp['Amount']} - {exp['Category']} \n{exp['Description']}")
            
# Total expenses
def total_expenses():
    expenses = load_expenses()
    total = sum(exp["Amount"] for exp in expenses)
    print(f"Total spent: {total}")
    
message = '''
--Expense Tracker--
1. Add expense
2. View expenses
3. View total expenses
4. Quit
'''

# Main menu
def main():
    
    while True:
        print(message)
        choice = input("Choose an option: ")
        
        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_expenses()
        elif choice == "4":
            print("Thank you, Goodbye")
            break
        else:
            print("Enter a valid option")
        
# Run the program
if __name__ == "__main__":
    main()