expense = {
    "description": "Lunch",
    "amount": 12.50,
    "category": "Food"
}

expense2 = {
    "description": "Train Ticket",
    "amount": 25.00,
    "category": "Travel"
}

expense3 = {
    "description": "Coffee",
    "amount": 3.00,
    "category": "Food"
}

expenses = [expense, expense2, expense3]

def show_expenses(expenses):
    for expense in expenses:
        print(f'{expense["description"]} - £{expense["amount"]:.2f} - {expense["category"]}')

def calculate_total(expenses):
    total = 0

    for expense in expenses:
        total += expense["amount"]

    return total

def calculate_average(expenses):
    if len(expenses) == 0:
        return 0

    total = calculate_total(expenses)
    average = total / len(expenses)

    return average





running = True

while running:
    print("==== BUDGET TRACKER ====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Calculate Total")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "4":
        running = False

        print("Exiting Budget Tracker. Goodbye!")
    elif choice == "2":
        show_expenses(expenses)
    elif choice == "3":
        total = calculate_total(expenses)
        print(f"Total spent: £{total:.2f}")
    elif choice == "1":
        valid_input = False
        description = input("Enter expense description: ")
        while not valid_input:
            try:
                amount = float(input("Enter expense amount: "))
                if amount >= 0:
                    valid_input = True
                else:
                    print("Invalid amount, amount cannot be negative")
            except ValueError:
                print("Invalid amount. Please enter a valid number.")
    
        category = input("Enter expense category: ")

        new_expense = {
            "description": description,
            "amount": amount,
            "category": category
        }

        expenses.append(new_expense)
        print("Expense added successfully!")
