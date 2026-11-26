print("---Expense Tracker: Week 5---")

budget = float(input("Enter your budget: $"))
expense1 = float(input("Enter your expense: $"))
expense2 = float(input("Enter your expense: $"))
expense3 = float(input("Enter your expense: $"))

total = expense1 + expense2 + expense3
remaining = budget - total

print("Total spent: $", total)
print("Money remaining: $", remaining)

if total < budget:
    print("Under Budget")
elif total == budget:
    print("At Budget")
else:
    print("Over Budget")