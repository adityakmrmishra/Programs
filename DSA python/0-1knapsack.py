# from asyncio.windows_events import NULL
# napsack_algo
def knapsack_algo(w, n, c, v):
    k = [[0 for x in range(c+1)] for x in range(n+1)]
    for i in range(n+1):
        for wi in range(c+1):
            if (i == 0 or w == 0):
                k[i][wi] = 0
            elif(w[i-1] <= wi):
                k[i][wi] = max(v[i-1]
                 + k[i-1][wi-w[i-1]],
                  k[i-1][wi])
            else:
                k[i][wi] = k[i-1][c]
    print( k[n][c])
    new_func(w,n, c, k)
    
#function for printing the index or position of max value items
def new_func(w,n, c, k):
    stack = []
    i=n
    j=c
    while(i!=0):
        if(k[i-1][j] != k[i][j]):
            stack.append(i)
            j = j-w[i-1]
        i=i-1
        # print('Initial stack')
        # print(stack)
    while (stack!=0):
        # print('item poped out')
        print(stack.pop())         



n = int(input("enter the no of elements:"))
c = int(input("enter the capacity:"))
w=[]
v=[]
for i in range(n):
    wt = int(input("enter the weight of the elements:"))
    val = int(input("enter the value of the elements:"))
    w.append(wt)
    v.append(val)
print(knapsack_algo(w, n, c, v))    
# v = [60, 100, 120]
# w = [10, 20, 30]
# c = 50
# n = len(v)



