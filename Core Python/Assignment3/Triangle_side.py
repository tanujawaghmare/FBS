#4. Write a program to input all sides of a triangle and check whether triangle is valid or not.

a = int(input("Side1:"))
b = int(input("Side2:"))
c = int(input("Side3:"))

if(a+b>c and b+c>a and a+c>b):
    print("Valid")
else:
    print("Invalid")