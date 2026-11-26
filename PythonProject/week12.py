
print("--- Expense Tracker: Week 12 ---")


class Expense:
    def __init__(self, name, amount, category):
        self.name = name
        self.amount = amount
        self.category = category

    def display(self):
        print(self.name, self.amount, self.category)


class ExpenseTracker:
    def __init__(self):
        self.expenses = []

    def add_expense(self, expense):
        self.expenses.append(expense)

    def display_expenses(self):
        for expense in self.expenses:
            expense.display()

    def total(self):
        result = 0
        for expense in self.expenses:
            result = result + expense.amount
        return result

    def save(self, filename):
        with open(filename, "w") as file:
            for expense in self.expenses:
                line = (expense.name + "," +
                        str(expense.amount) + "," +
                        expense.category + "\n")
                file.write(line)

    def load(self, filename):
        self.expenses = []
        with open(filename, "r") as file:
            for line in file:
                parts = line.strip().split(",")
                if len(parts) == 3:
                    name = parts[0]
                    amount = float(parts[1])
                    category = parts[2]
                    self.add_expense(
                        Expense(name, amount, category))


tracker = ExpenseTracker()

tracker.add_expense(Expense("Lunch", 12.50, "Food"))
tracker.add_expense(Expense("Bus", 2.00, "Transport"))
tracker.add_expense(Expense("Notebook", 5.25, "School"))

tracker.save("expenses.txt")
print("Saved expenses to expenses.txt")

loaded_tracker = ExpenseTracker()
loaded_tracker.load("expenses.txt")

print("Expenses read from the file:")
loaded_tracker.display_expenses()

print("Total:", loaded_tracker.total())
print("Ready for Week 13!")
