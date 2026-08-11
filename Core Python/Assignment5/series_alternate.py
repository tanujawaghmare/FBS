x = int(input("Enter x:"))
n = int(input("Enter terms:"))
sum = 0
sign = 1

for  i in range(1, n+1):
    term = (x ** i) / (2*i - 1)
    sum += sign * term
    sign *= -1

print("Sum:", sum)