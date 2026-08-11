#12. Write a program to check if given 3 digit number is a palindrome or not.

num = int(input("Enter number:"))

rev = (num % 10)*100 + ((num // 10)%10)*10 + (num // 100)

if(num == rev):
    print("Palindrome")
else:
    print("Not Palindrome")