# Find the largest of two numbers using if

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

if a > b:
    print("First number is larger")
elif b > a:
    print("Second number is larger")
else:
    print("Both numbers are equal")
    