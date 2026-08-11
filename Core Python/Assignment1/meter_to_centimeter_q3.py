# Convert distant given in feet and inches into meter and centimeter.

feet = int(input("Enter feet:"))
inch = int(input("Enter inches:"))

total_inches = feet*12 + inch
cm = total_inches*2.54
meter = cm/100

print("Meters=", round(meter, 2))
print("Centimeter=", round(cm, 2))
