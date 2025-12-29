# Convert temperature from 
# Celsius to Fahrenheit using variables

celsius = float(input("Enter temperature in Celsius: "))
try:
    celsius = float(celsius)
    fahrenheit = (celsius * 9/5) + 32
    print(f"{celsius}°C is equal to {fahrenheit}°F")
except ValueError:
    print("Please enter a valid number for Celsius temperature.")