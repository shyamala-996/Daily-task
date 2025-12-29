# Assign result division (First/Second/Third class)
marks = int(input("Enter the marks obtained: "))
if marks >= 65:
    print("First class")
elif 50 <= marks < 65:
    print("Second class")
elif 35 <= marks < 50:
    print("Third class")
else:
    print("Fail")