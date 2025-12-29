# Identify weekday or weekend based on day number
day_number = int(input("Enter a day number (1-7): "))
if day_number == 1:
    print("Monday- Its a weekday")
elif day_number == 2:
    print("Tuesday- Its a weekday")
elif day_number == 3:
    print("Wednesday- Its a weekday")
elif day_number == 4:
    print("Thursday- Its a weekday")
elif day_number == 5:
    print("Friday- Its a weekday")
elif day_number == 6:
    print("Saturday- Its a weekend")
elif day_number == 7:
    print("Sunday- Its a weekend")
else:
    print("Invalid input. Please enter a number between 1 and 7.")