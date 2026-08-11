# Input 5 subject marks from user and display grade(eg.First class,Second class ..)

total = 0

for i in range(5):
    m = int(input("Marks:"))
    total += m
avg = total / 5

if avg >= 60:
    print("First Class")
else:
    if(avg >= 50):
        print("Second Class")
    else:
        if(avg >= 40):
            print("Pass")
        else:
            print("Fail")
