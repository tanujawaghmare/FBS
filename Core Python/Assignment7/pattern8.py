
k = 2*6-2
for i in range(1, 6):
    for j in range(1, i+1):
        print(j, end=" ")

    for j in range(k):
        print(" ", end=" ")

    for j in range(i, 0, -1):
            print(j, end=" ")
    k -= 2   
    print()