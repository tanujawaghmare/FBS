#11. Accept age of five people and also per person ticket amount and then calculate total
# amount to ticket to travel for all of them based on following condition :
# a. Children below 12 = 30% discount
# b. Senior citizen (above 59) = 50% discount
# c. Others need to pay full.

total = 0

for i in range(5):
    age = int(input("Age:"))
    price = int(input("Price:"))

    if(age < 12):
        price = price - (price*0.30)
    else:
        if(age > 59):
            price = price -(price * 0.50)

            total += price
print("Total =", total)