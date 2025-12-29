# Find the type of triangle based on side lengths

def triangle_type (a, b, c):
    if a <= 0 or b <= 0 or c <= 0:
        return "Not an triangle"
    elif a == b == c:
        return "Equilateral triangle"
    elif a == b or b == c or a == c:
        return "Isosceles triangle"
    else:
        return "Scalene triangle"
    
# Example

a = float(input("Enter length of side a: "))
b = float(input("Enter length of side b: "))
c = float(input("Enter length of side c: "))    
result = triangle_type(a, b, c)
print(result)