# Travel Budget Planner
hotel = float(input("Hotel cost: "))
food = float(input("Food cost: "))
transport = float(input("Transport cost: "))

total_budget = hotel + food + transport
user_budget = float(input("Your total budget: "))

affordable = user_budget >= total_budget

print("Total Expense:", total_budget)
print("Affordable:", affordable)