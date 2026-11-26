print("--- Expense Tracker: Week 4 ---")

budget = float(input("Enter your budget: $"))
expense1 = float(input("Enter your expense 1: $"))
expense2 = float(input("Enter your expense 2: $"))
expense3 = float(input("Enter your expense 3: $"))

total = expense1 + expense2 + expense3
remaining = budget - total

print("Total spent: $", total)
print("Money remaining: $", remaining)