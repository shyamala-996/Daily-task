# Assign grades based on marks using if-elif-else

def assign_grade(marks):
    marks = int(marks)

    if marks >= 90:
        return 'A'
    elif marks >= 80:
        return 'B'
    elif marks >=70:
        return 'C'
    elif marks >= 60:
        return 'D'
    elif marks >= 50:
        return 'E'
    elif marks >= 40:
        return 'U'
    else:
        return 'F'

# Example

marks = float(input("Enter your marks:"))
grade = assign_grade(marks)

print("Your grade is:", grade)