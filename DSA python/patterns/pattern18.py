for i in range(0,5):
    print()
    for j in range(i,5):
        print("*", end ='')
    for k in range(0,2*i):
        print(end =' ')    
    for j in range(5,i,-1):
        print("*", end ='') 

for i in range(4,-1,-1):
    print()
    for j in range(i,5):
        print("*", end ='')
    for k in range(0,2*i):
        print(end =' ')    
    for j in range(5,i,-1):
        print("*", end ='')     