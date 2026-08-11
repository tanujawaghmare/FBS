# 1. pass : to neglect expected indentetion error
# for i in range(1, 10):
    # pass

# 2. break: to terminate the loop
# for i in range(1, 11):
    # if(i == 3):
        # break
    # print(i)

# 3. continue: to stop current iteration only
# for i in range(1, 11):
    # if(i == 3):
        # continue
    # print(i)

# 4. else:(IMP) will execute when loop executed successfully.
for i in range(1, 5):
    if(i == 3):
        break
    print(i)
else:
    print('For loop execute successfully.')