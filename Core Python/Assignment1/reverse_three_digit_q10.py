# Write a program to reverse three-digit number.

num = int(input("Enter three digit number:"))

rev = (num % 10)* 100 + ((num // 10)% 10)* 10 +(num // 100)

print("Reverse Number=", rev)

