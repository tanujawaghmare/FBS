# Armstrong Number

def is_armstrong(n):
    temp = n
    digits = len(str(n))
    s  = 0

    while temp > 0:
        d = temp % 10
        s += d ** digits
        temp //= 10

    return s == n 

n = int(input("Enter number:"))
if(is_armstrong(n)):
    print("Armstrong Number")
else:
    print("Not Armstrong Number") 