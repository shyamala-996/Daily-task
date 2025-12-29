# Compare two numbers and print the difference
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

if num1 > num2:
    diff = num1 - num2
    print(f"The difference is {diff}.")
elif num2 > num1:
    diff = num2 - num1
    print(f"The difference is {diff}.")
else:
    print("The numbers are equal and = Zero.")
