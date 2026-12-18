
def calculate_total(expenses):
    total = 0

    for expense in expenses:
        total += expense.amount

    return total


def calculate_average(expenses):
    if len(expenses) == 0:
        return 0

    return calculate_total(expenses) / len(expenses)


def filter_by_category(expenses, category):
    found_expenses = []

    for expense in expenses:
        if expense.category.lower() == category.lower():
            found_expenses.append(expense)

    return found_expenses
