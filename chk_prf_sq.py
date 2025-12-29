# Check whether a number is a perfect square (basic logic)

num = int(input("Enter the number:"))

if num < 0:
    print("Negative numbers cannot be perfect squares.")
else:
    sqrt_num = int(num ** 0.5)
    if sqrt_num * sqrt_num == num:
        print("It is a perfect square.")
    else:
        print("It is not a perfect square.")
