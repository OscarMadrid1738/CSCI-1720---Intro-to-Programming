print("--- Expense Tracker: Week 8 ---")

budget = float(input("Enter your budget: $"))
number_expenses = int(input("How many expenses? "))

while number_expenses <= 0:
print("Please enter a number greater than zero.")
number_expenses = int(input("How many expenses? "))

expenses = []

for i in range(number_expenses):
print("Expense", i + 1)
name = input("Enter expense name: ")
amount = float(input("Enter expense amount: $"))
category = input("Enter category: ")

expense = {
"name": name,
"amount": amount,
"category": category
 }
expenses.append(expense)

total = 0.0
print("--- Your Expenses ---")

for expense in expenses:
print(expense["name"], "-", expense["category"],
"- $", expense["amount"])
total = total + expense["amount"]

remaining_budget = budget - total
print("Total spent: $", total)
print("Money remaining: $", remaining_budget)

if total < budget:
print("Under Budget")
elif total == budget:
print("At Budget")
else:
print("Over Budget")