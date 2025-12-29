# Validate user login using username and password

user_login = input("Enter your username: ")
password = input("Enter your password: ")

crt_username = "Master_mind"
crt_password = "open@123"

if user_login == crt_username and password == crt_password:
    print("Login Successful")
else:
    print("Invalid Credentials")
    