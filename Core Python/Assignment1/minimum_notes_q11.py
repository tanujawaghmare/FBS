# Write a program to accept an integer amount from user and tell minimum
# number of notes needed for representing that amount.

amount = int(input("Enter amount: "))

print("Entered amount =", amount)

# 2000 notes
note2000 = amount // 2000
amount = amount % 2000

# 500 notes
note500 = amount // 500
amount = amount % 500

# 100 notes
note100 = amount // 100
amount = amount % 100

# 10 notes
note10 = amount // 10
amount = amount % 10

print("Minimum number of notes:")
print("2000 =", note2000)
print("500 =", note500)
print("100 =", note100)
print("10 =", note10)