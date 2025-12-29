# Store and display student details using variables

a1  = input("Enter class name: ")
a2 = input("Enter student name: ")
a3 = int(input("Enter stdent roll number: ")) 
a4 = float(input("Enter student percentage: "))

if a4 >= 40:
    result = "Pass"
else:
    result = "Fail"

print("\nStudent Details:")
print("Class Name      :", a1)
print("Student Name    :", a2)
print("Roll Number     :", a3)
print("Total Marks     :", a4)
print("Result          :", result)  

