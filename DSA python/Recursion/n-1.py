def nameNtimes(n,c):
    if(c<1):
        return
    print(c)
    c-=1
    nameNtimes(n,c)    
    

n= int(input("Enter no. to print: "))
nameNtimes(n,n) 