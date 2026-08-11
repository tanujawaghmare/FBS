# 5. WAP to print fibonacci series upto n.

n = int(input("Enter number:"))
a,b = 0, 1

for i in range(n):
    print(a)
    a, b = b, a + b