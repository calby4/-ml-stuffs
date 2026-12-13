# Calculate total spending
def calculate_total(expenses):
    total = 0

    for expense in expenses:
        total += expense["amount"]

    return total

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

# Calculate average spending
def calculate_average(expenses):
    if len(expenses) == 0:
        return 0

    total = calculate_total(expenses)
    average = total / len(expenses)

    return average
