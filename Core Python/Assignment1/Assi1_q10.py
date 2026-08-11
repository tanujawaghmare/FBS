# Write a program to calculate area of an equilateral triangle.

import math

a = float(input("Side:"))

area = (math.sqrt(3)/4)*a*a

print("Area =", round(area, 2))