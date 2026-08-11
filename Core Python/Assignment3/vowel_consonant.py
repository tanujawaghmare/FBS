#2. Write a program to input any alphabet and check whether it is vowel or consonant.

ch = input("Enter alphabet:")

if ch in "aeiouAEIOU":
    print("Vowel")
else:
    print("Consonant")