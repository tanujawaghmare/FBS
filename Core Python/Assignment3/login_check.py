#7. Write a program to check if user has entered correct userid and password.

uid = input("User id:")
pwd = input("Password:")

if(uid == "rutuja"):
    if(pwd == "1234"):
        print("Login Success")
    else:
        print("Wrong Password")
else:
     print("Wrong User Id")