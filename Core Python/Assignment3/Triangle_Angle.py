#3. Write a program to input angles of a triangle and check whether triangle is valid or not.

a = int(input("Angle1:"))
b = int(input("Angle2:"))
c = int(input("Angle3:"))

if(a+b+c == 180):
    print("Valid")
else:
    print("Invalid")