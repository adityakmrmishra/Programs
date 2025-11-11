for i in range(1,6):
    print("")
    if(i % 2 == 0):
        k = 0
    else: k = 1
    for j in range(k,i+k):
        if (j %2 == 0):
            print("0",end="")  
        else:
            print("1",end="")    