# WAP to calculate selling price of book based on cost price and discount.

cp = float(input("Enter cost price:"))
discount = float(input("Enter discount %:"))

sp = cp - (cp*discount/100)
print("Sellint Price =",sp)