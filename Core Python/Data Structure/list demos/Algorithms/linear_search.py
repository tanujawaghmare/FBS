def linearSearch(li, search_ele):
    for ind in range(0, len(li)):
        if(li[ind] == search_ele):
            return ind
    else:
            return -1

li = [10, 20, 30, 40, 50, 60]
ele = int(input("Enter element to find:"))
res = linearSearch(li, ele)
if(res != -1):
    print(f"{ele} is present in list {res}.")
else:
    print(f"{ele} is not present in list.") 

