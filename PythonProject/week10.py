print("--- Expense Tracker: Week 10 ---")

class Expense:
    def __init__(self, name, amount, category):
        self.name = name
        self.amount = amount
        self.category = category

    def display(self):
        print("Expense:", self.name)
        print("Amount:", self.amount)
        print("Category:", self.category)

lunch = Expense("Lunch", 12.50, "Food")
lunch.display()
print("Ready for Week 11!")