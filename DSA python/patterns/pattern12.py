for i in range(2,6):
    for j in range(1,i):
        print(j, end ='')

    for k in range(10 - 2 * i):
        print(end =' ')

    for j in range(i-1,0,-1):
        print(j, end ='')       

    print()
