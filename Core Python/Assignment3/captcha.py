# WAP to prompt user to enter userid and password. After verifying
# userid and password display a 4 digit random number and ask user to enter the
# same. If user enters the same number then show him success message otherwise failed. 

import random

uid = input("User id:")
pwd = input("Password:")

if(uid == "urmila"):
    if(pwd == "1234"):
        num = random.randint(1000, 9999)
        print("Enter :", num)

        user = int(input("Enter number:"))
        if(user == num):
            print("Success")
        else:
            print("captcha wrong")
    else:
        print("wrong password")
else:
    print("wrong user id")