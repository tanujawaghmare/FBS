#1.  user id & password(3 Attempts)

correct_id = "om"
correct_pass = "123"

for i in range(3):
    uid = input("Enter User ID:")
    pwd = input("Enter Password:")

    if(uid == correct_id and pwd == correct_pass):
        print("Login Successful")
        break
    else
        print("Wrong Credential")
else:
    print("Account blocked after 3 attempts")
