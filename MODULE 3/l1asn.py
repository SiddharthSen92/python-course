import math

def circumference(radius):
    return 2 * math.pi * radius

r = float(input("Enter the radius of the circle: "))

result = circumference(r)

print("Circumference of the circle:", result)