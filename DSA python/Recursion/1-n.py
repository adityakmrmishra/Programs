def nameNtimes(n,c):
    if(c>n):
        return
    print(c)
    # c+=1
    nameNtimes(n,c+1)    
    

n= int(input("Enter no. to print: "))
nameNtimes(n,1)  