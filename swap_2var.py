# Swap two variables without using a temporary variable

def swap(a, b):
    a = a+b
    b = a-b  
    a = a-b  
    return a,b  

# example
x = 500
y = 900
x,y = swap (x,y)
print("Before swapping: x =", 500, ", y =", 900)
print("After swapping: x =", x, ", y =", y)

