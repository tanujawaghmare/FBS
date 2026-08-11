#3.  Ticket cost with discount

n = int(input("Enter number of passengers:"))
price = float(input("Enter ticket price:"))
total = 0

for i in range(n):
    age = int(input("Enter age:"))

    if(age < 12):
        cost = price * 0.70
    else:
        if(age > 59):
            cost = price * 0.50
        else:
            cost = price

    total += cost
print("Total Amount:", total)
