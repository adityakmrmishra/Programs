
    #     *
    #    ***
    #   *****
    #  *******
    # *********

for i in range(2,11,2):
    for a in range(int((11 - i - 1)/2),0,-1):
        print(" ", end='')
    for j in range(1,i):
        print("*",end='')  
    print()