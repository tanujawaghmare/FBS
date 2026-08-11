# WAP to check if person is eligible to marry or not (male age >=21 and female age>=18).

gender = input("Gender:")
age = int(input("Age:"))

if(gender == "Male"):
    if(age >= 21):
        print("Eligible")
    else:
        print("Not Eligible")
else:
    if(gender == "Female"):
        if(age >= 18):
            print("Eligible")
        else:
            print("Not Eligible")