# Validate password length using condition
password = input("Enter a password: ")
if len(password) >= 4:
    print("Password is valid.")
else:
    print("Password is invalid.")
    