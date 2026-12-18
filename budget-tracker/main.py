
from expense import Expense
from storage import load_expenses, save_expenses

from expenses.expenses import calculate_total, calculate_average
from expenses.reports import calculate_category_totals


expenses = load_expenses()


def show_expenses(expenses):
    if len(expenses) == 0:
        print("No expenses recorded.")
        return

    for expense in expenses:
        print(expense)


def delete_expense(expenses):
    search_expense = input("What expense do you want to remove? ").strip()

    matching_expenses = []

    for expense in expenses:
        if expense.description.lower() == search_expense.lower():
            matching_expenses.append(expense)

    if len(matching_expenses) == 0:
        print("Expense not found.")
        return False

    if len(matching_expenses) > 1:
        print("Multiple expenses found:")

        for i, expense in enumerate(matching_expenses, start=1):
            print(f"{i}. {expense}")

        try:
            choice = int(input("Enter the number of the expense to delete: ")) - 1

            if 0 <= choice < len(matching_expenses):
                expenses.remove(matching_expenses[choice])
            else:
                print("Invalid selection.")
                return False

        except ValueError:
            print("Please enter a valid number.")
            return False

    else:
        expenses.remove(matching_expenses[0])

    print(f"{search_expense} deleted successfully!")
    return True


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

    if choice == "1":

        description = input("Enter expense description: ").strip()

        while not description:
            print("Description cannot be empty.")
            description = input("Enter expense description: ").strip()

        valid_input = False

        while not valid_input:
            try:
                amount = float(input("Enter expense amount: "))

                if amount >= 0:
                    valid_input = True
                else:
                    print("Invalid amount, amount cannot be negative.")

            except ValueError:
                print("Invalid amount. Please enter a valid number.")

        category = input("Enter expense category: ").strip()

        while not category:
            print("Category cannot be empty.")
            category = input("Enter expense category: ").strip()

        new_expense = Expense(description, amount, category)

        expenses.append(new_expense)

        save_expenses(expenses)

        print("Expense added successfully!")

    elif choice == "2":

        show_expenses(expenses)

    elif choice == "3":

        total = calculate_total(expenses)
        print(f"Total spent: £{total:.2f}")

    elif choice == "4":

        category_totals = calculate_category_totals(expenses)

        if not category_totals:
            print("No expenses recorded.")
        else:
            for category, total in category_totals.items():
                print(f"{category}: £{total:.2f}")

    elif choice == "5":

        average = calculate_average(expenses)
        print(f"Average spent: £{average:.2f}")

    elif choice == "6":

        deleted = delete_expense(expenses)

        if deleted:
            save_expenses(expenses)

    elif choice == "7":

        running = False
        print("Exiting Budget Tracker. Goodbye!")

    else:

        print("Invalid choice. Please select an option from 1 to 7.")
