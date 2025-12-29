# Find the largest of three numbers

def large_num(a, b, c):
    if a == b == c:
        return "All numbers are equal"
    elif a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c

# Example
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))

result = large_num(a, b, c)
print("The largest number is:", result)