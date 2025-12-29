# Check whether a number lies within a given range

num = float(input("Enter a number: "))
lower_bound = float(input("Enter the lower bound of the range: "))
upper_bound = float(input("Enter the upper bound of the range: "))
if lower_bound <= num <= upper_bound:
    print("The number lies within the given range.")
else:
    print("The number is outside the given range.")
    