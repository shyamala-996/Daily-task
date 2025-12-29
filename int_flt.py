# Check whether input is integer or float
data = input("Enter a number: ")
try:
    num = float(data)
    if num.is_integer():
        print("Confirmed: Data type is Integer")
    else:
        print("Confirmed: Data type is Float")
except ValueError:
    print("The input is not a valid number")

    