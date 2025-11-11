def nameNtimes(name,n,c):
    if(c>n):
        return
    print(name)
    c+=1
    nameNtimes(name,n,c)    
    

n= int(input("Enter how many times to print: "))
name = input("Enter your name:")
nameNtimes(name,n,1) 