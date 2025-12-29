# Determine loan eligibility based on salary and age
salary = float(input("Enter your monthly salary: "))
age = int(input("Enter your age: "))

if salary >= 20000 and age >= 21:
    print("You are eligible for a loan.")
else:
    print("You are not eligible for a loan.")