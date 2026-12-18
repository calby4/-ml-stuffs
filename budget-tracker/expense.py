
class Expense:
    def __init__(self, description, amount, category):
        self.description = description
        self.amount = amount
        self.category = category

    def update_amount(self, new_amount):
        if new_amount >= 0:
            self.amount = new_amount
        else:
            print("Amount cannot be negative.")

    def update_category(self, new_category):
        if new_category.strip():
            self.category = new_category.strip()
        else:
            print("Category cannot be empty.")

    def update_description(self, new_description):
        if new_description.strip():
            self.description = new_description.strip()
        else:
            print("Description cannot be empty.")

    def to_dict(self):
        return {
            "description": self.description,
            "amount": self.amount,
            "category": self.category
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["description"],
            data["amount"],
            data["category"]
        )

    def __str__(self):
        return f"{self.description} - £{self.amount:.2f} - {self.category}"
