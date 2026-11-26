print("--- Expense Tracker: Week 7 ---")

def recursive_total(remaining):
    if remaining == 0:
        return 0.0
    else:
        expense = float(input("Enter an expense: $"))
        return expense + recursive_total(remaining - 1)

budget = float(input("Enter your budget: $"))
number_expenses = int(input("How many expenses? "))

while number_expenses <= 0:
    print("Please enter a number greater than zero.")
    number_expenses = int(input("How many expenses? "))

total = recursive_total(number_expenses)
remaining_budget = budget - total

print("Total spent: $", total)
print("Money remaining: $", remaining_budget)

if total < budget:
    print("Under Budget")
elif total == budget:
    print("At Budget")
else:
    print("Over Budget")