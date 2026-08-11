# Write a program to calculate profit or loss.

cp = int(input("Cost Price:"))
sp = int(input("Seling Price:"))

if(sp>cp):
    print("Profit", sp - cp)
else:
    if (cp>sp):
        print("Loss",cp - sp)
    else:
        print("No Profit No Loss")