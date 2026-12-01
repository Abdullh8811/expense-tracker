print("=== Expense Tracker ===")

budget = float(input("Monthly budget: "))
rent = float(input("Rent: "))
food = float(input("Food: "))
transport = float(input("Transport: "))

total = rent + food + transport
remaining = budget - total

print("Total spent:", total)
print("Remaining:", remaining)

if remaining < 0:
    print("Warning: You are over budget!")
elif remaining < budget * 0.1:
    print("Be careful: less than 10% left")
else:
    print("Good Job! You are within budget")  
    