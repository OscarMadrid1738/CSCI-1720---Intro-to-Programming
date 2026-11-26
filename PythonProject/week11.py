print("--- Expense Tracker: Week 11 ---")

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
bus = Expense("Bus", 2.00, "Transport")
notebook = Expense("Notebook", 5.25, "School")

expenses = [lunch, bus, notebook]
total = 0

for expense in expenses:
    expense.display()
    total = total + expense.amount

print("Total spent:", total)
print("Ready for Week 12!")