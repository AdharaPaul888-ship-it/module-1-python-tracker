print(' "Welcome to Daily Life Tracker Program" ') #2

#3
x = input("Enter your name: ")
to_hours = float(input("Enter your total available hour:" ))
da_budget= float(input("Enter daily budget: "))

#4
python_hours = float(input("Hours for studying Python: "))
coding_hours = float(input("Hours for practicing coding: "))
other_hours = float(input("Hours for other activities: "))
to_act_hours = python_hours + coding_hours + other_hours
print("Total planned activity hours:", to_act_hours)

# 5
food_expense = float(input("Enter food expense: "))
transport_expense = float(input("Enter transportation expense: "))
other_expense = float(input("Enter other expense: "))
to_expense = food_expense + transport_expense + other_expense
print("Total daily expense:", to_expense)

#6

if to_act_hours > to_hours:
    print("You have planned more hours than available.")
else:
    print("Your daily plan is realistic.")
    
    #7
    
if to_expense > da_budget:
    print("You have exceeded your daily budget.")
else:
    print("You are within your daily budget.")
    
    #8
    
remaining_budget = da_budget - to_expense
print("Daily Life Tracker Report")
print("Name:", x)
print("Total Planned Hours:", to_act_hours)
print("Available Hours:", to_hours)

print("Total Expenses:", to_expense)
print("Remaining Budget:", remaining_budget)

