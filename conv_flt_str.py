# Convert integer to float and string

num = input("Enter an integer: ")

try:
    int_value = int(num)
    float_value = float(int_value)
    str_value = str(int_value)

    print("Float value:", float_value)
    print("String value:", str_value)

except ValueError:
    print("Error: Please enter a valid integer.")

