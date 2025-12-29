# Assign ticket price based on age category
age = int(input("Enter the age:"))

if age < 0:
    print("Invalid age.")
elif age <= 12:
    print("Ticket price is $10.")
elif age <= 65:
    print("Ticket price is $20.")
else:
    print("Ticket price is $15.")