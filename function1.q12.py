import math

def hypotenuse(a, b):
    return math.sqrt(a ** 2 + b ** 2)

a = float(input("Enter base: "))
b = float(input("Enter height: "))
print(hypotenuse(a, b))
