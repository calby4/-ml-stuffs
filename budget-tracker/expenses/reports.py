
from .expenses import calculate_total, filter_by_category


def calculate_category_totals(expenses):
    category_totals = {}

    categories = set()

    for expense in expenses:
        categories.add(expense.category)

    for category in categories:
        category_expenses = filter_by_category(expenses, category)

        category_total = calculate_total(category_expenses)

        category_totals[category] = category_total

    return category_totals
