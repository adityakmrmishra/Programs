def mergeSort(array):
    if len(array)>1:
        m=len(array)//2
        # print(m)
        l=array[:m]
        # print(l)
        r=array[m:]
        # print(r)
        mergeSort(l)
        mergeSort(r)
    
        i=j=k=0
        while i<len(l) and j<len(r):
            if l[i] < r[j]:
                array[k]=l[i]
                i+=1
            else:
                array[k]=r[j]
                j+=1
            k+=1        
        while  i<len(l):
            array[k]=l[i]
            i+=1
            k+=1
        while  j<len(r):
            array[k]=r[j]
            j+=1
            k+=1    


n=int(input("enter the size of array: "))
print("Enter the elements of the array: ")
array=[]
for i in range(0,n):
    item = int(input())
    array.append(item)
print(array)
mergeSort(array )
print("Sorted array is : ")
# for i in range(n):
print(array)
# print()    