# 5. Write a program to check whether the triangle is equilateral, isosceles or scalene
# triangle.

a = int(input("Side1:"))
b = int(input("Side2:"))
c = int(input("Side3:"))

if a == b and b == c:
    print("Equilateral:")
else:
    if a == b or b == c or a == c:
        print("Isoscles")
    else:
        print("Scalene")