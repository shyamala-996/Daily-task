# Check whether a number is a single-digit,
# double-digit, or multi-digit

num = int(input("Enter a number: "))

if -9 <= num <= 9:
    print("Single-digit number")
elif -99 <= num <= -10 or 10 <= num <= 99:
    print("Double-digit number")
else:
    print("Multi-digit number")

