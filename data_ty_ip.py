# Find the data type of user input
data = input("Enter some data: ")

try:
    value = eval(data)
    print("Confirmed: Data type is", type(value).__name__)
except:
    print("Confirmed: Data type is string")