# Write a program to swap two numbers without using third variable.

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

# Before swapping
print("Before swapping:")
print("a =", a)
print("b =", b)

# Swapping logic
a = a + b
b = a - b
a = a - b

# After swapping
print("After swapping:")
print("a =", a)
print("b =", b)