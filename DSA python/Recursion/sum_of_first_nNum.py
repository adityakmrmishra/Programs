def sum_n_natural(n):
    if(n == 1):
        return 1
    return n + sum_n_natural(n - 1)
    

n= int(input("Enter no. to print sum: "))
p=sum_n_natural(n) 
print(p) 