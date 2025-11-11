def countingSort(array):
    b=[0]*len(array)
    # find the largest element of array
    max=array[0]
    for i in range(1,len(array)):
        if array[i]>max:
            max=array[i]
    print(max)
    c=[0]*10
    print(c)
    for i in range(0,len(array)):
        c[array[i]] +=1
    print(c)    
    for i in range(1,10):
        c[i] += c[i - 1]
    print(c) 
    # i=n-1    
    # while i>=0:
    for i in  reversed(range(len(array))):
        b[c[array[i]]-1] = array[i]
        c[array[i]]-=1
        # i-=1
    print(b)    
    for i in range(0,len(array)):
        array[i] = b[i]    
            


n=int(input("enter the size of array: "))
print("Enter the elements of the array: ")
array=[]
for i in range(0,n):
    item = int(input())
    array.append(item)
print(array)
countingSort(array)
print("Sorted array is : ")
print(array)