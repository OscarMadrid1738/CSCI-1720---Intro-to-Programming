print("---Expense tracker: Week 6---")

budget = float(input("Enter your budget: $"))
number_expenses = int(input("How many expenses do you want to enter?"))

while number_expenses <= 0:
     print("Please enter a number greater than zero.")
     number_expenses = int(input("How many expenses do you want to enter? "))

     total = 0.0
     count = 1

     while count <=number_expenses:
         expense = float(input("Enter your expense: $"))
         total = total + expense
         count = count + 1

         remaining = budget-total

         print("Total spent: $", total)
         print("Money remaining: $", remaining)

         if total < budget:
             print("Under Budget")
         elif total == budget:
             print("At budget")
         else:
             print("Over Budget")