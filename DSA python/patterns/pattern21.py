#   4 4 4 4  4 4 4 
#   4 3 3 3  3 3 4 
#   4 3 2 2  2 3 4  
#   4 3 2 1  2 3 4 

#   4 3 2 2 2 3 4 
#   4 3 3 3 3 3 4 
#   4 4 4 4 4 4 4 
k=4
size=2*k-1
a=[[0 for i in range(size)]for j in range(size)]

for i in range(0,k):
    for j in range(i,size-i):
            a[i][j]=k
            a[size-i-1][j]=k
            a[j][i]=k
            a[j][size-i-1]=k
    k-=1



for i in range(size):
    for j in range(size): 
        print( a[i][j],end=" ")
    print("")     

        



# n=4
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         print(n - min(i,j)+1,end="")
#     for j in range(n-1,0,-1):
#         print(n - min(i,j)+1,end="")
#     print("")  

# for i in range(n-1,0,-1):
#     for j in range(1,n+1):
#         print(n - min(i,j)+1,end="")
#     for j in range(n-1,0,-1):
#         print(n - min(i,j)+1,end="")
#     print("")    