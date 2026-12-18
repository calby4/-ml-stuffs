
import json
from expense import Expense


def load_expenses(filename="expenses.json"):
    try:
        with open(filename, "r") as file:
            expense_data = json.load(file)

    except FileNotFoundError:
        return []

    return [Expense.from_dict(data) for data in expense_data]


def save_expenses(expenses, filename="expenses.json"):
    expense_data = [expense.to_dict() for expense in expenses]

    with open(filename, "w") as file:
        json.dump(expense_data, file, indent=4)
