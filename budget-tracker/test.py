
import json

# Load saved expenses
try:
    with open("expenses.json", "r") as file:
        expenses = json.load(file)
except FileNotFoundError:
    expenses = []


# Display all expenses
def show_expenses(expenses):
    for expense in expenses:
        print(
            f'{expense["description"]} - '
            f'£{expense["amount"]:.2f} - '
            f'{expense["category"]}'
        )


# Calculate total spending
def calculate_total(expenses):
    total = 0

    for expense in expenses:
        total += expense["amount"]

    return total


# Calculate average spending
def calculate_average(expenses):
    if len(expenses) == 0:
        return 0

    total = calculate_total(expenses)
    average = total / len(expenses)

    return average


# Delete an expense
def delete_expense(expenses):
    found = False
    matching_expenses = []
    search_expense = input("What expense do you want to remove? ")

    # Find all matching expenses
    for expense in expenses:
        if expense["description"] == search_expense:
            matching_expenses.append(expense)

    # Multiple matches
    if len(matching_expenses) > 1:
        print("Multiple expenses found:")

        for i, expense in enumerate(matching_expenses, start=1):
            print(
                f"{i}. {expense['description']} - "
                f"£{expense['amount']:.2f} - "
                f"{expense['category']}"
            )

        try:
            choice = int(input("Enter the number of the expense to delete: ")) - 1

            if 0 <= choice < len(matching_expenses):
                expenses.remove(matching_expenses[choice])
                found = True
            else:
                print("Invalid selection.")

        except ValueError:
            print("Please enter a valid number.")

    # No matches
    elif len(matching_expenses) == 0:
        print("Expense not found.")

    # Exactly one match
    else:
        expenses.remove(matching_expenses[0])
        found = True

    if found:
        print(f"{search_expense} deleted successfully!")



# Calculate spending by category
def calculate_category_totals(expenses):
    category_totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        if category in category_totals:
            category_totals[category] += amount
        else:
            category_totals[category] = amount

    return category_totals


# Main menu
running = True

while running:
    print("\n==== BUDGET TRACKER ====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Calculate Total")
    print("4. Calculate Category Totals")
    print("5. Calculate Average")
    print("6. Delete Expense")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "7":
        running = False
        print("Exiting Budget Tracker. Goodbye!")

    elif choice == "2":
        show_expenses(expenses)

    elif choice == "3":
        total = calculate_total(expenses)
        print(f"Total spent: £{total:.2f}")

    elif choice == "4":
        category_totals = calculate_category_totals(expenses)

        for category, total in category_totals.items():
            print(f"{category}: £{total:.2f}")

    elif choice == "6":
        delete_expense(expenses)

        # Save updated expenses to JSON
        with open("expenses.json", "w") as file:
            json.dump(expenses, file)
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

        # Save updated expenses to JSON
        with open("expenses.json", "w") as file:
            json.dump(expenses, file)

        print("Expense added successfully!")

    elif choice == "5":
        average = calculate_average(expenses)
        print(f"Average spent: £{average:.2f}")

    else:
        print("Invalid choice. Please select an option from 1 to 5.")
