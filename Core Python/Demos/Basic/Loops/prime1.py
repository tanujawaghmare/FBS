num = int(input('Enter number:'))

if(num > 1): #Entry point
    for i in range(2, num // 2 + 1): #floor division number ki aadhi value ke liye lete hai
        print(i)
        if(num % i == 0):
            print(f'{num} is not a prime number.')
            break
    else:
        print(f'{num} is a prime number.')
else:
    print(f'{num} is not a prime number.')
    