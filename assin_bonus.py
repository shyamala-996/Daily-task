# Assign bonus based on salary conditions

salary = float(input("Enter the salary: "))
if salary >= 50000:
    bonus = 5000
elif salary >= 30000:
    bonus = 3000
else:
    bonus = 2000
print("The bonus is:", bonus)



