# Check whether a number is a multiple of another number

num = int(input("Enter the first number (num): "))
multiple_of = int(input("Enter the second number (multiple_of): "))
if num % multiple_of == 0:
    print(f"{num} is a multiple of {multiple_of}.")
elif num % multiple_of != 0:
    print(f"{num} is not a multiple of {multiple_of}.")
else:
    print("Invalid input.")

    

