# Write a Program to input two angles from user and find third angle of the
# triangle.

a = float(input("Enter Angle 1:"))
b = float(input("Enter Angle 2:"))

c = 180 - (a + b)

print("Third Angle = ", c)