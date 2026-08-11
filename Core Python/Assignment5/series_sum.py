#N+N2+N3...Nn

n = int(input("Enter n:"))
sum = 0

for i in range(1, n+1):
    sum += n ** i

print("Sum:", sum)