def bubbleSort(array):
    c=0
    for j in range(0,n-1):
        if array[j]>array[j+1]:
            array[j],array[j+1] = array[j+1],array[j]
            c += 1
    if c == 0:
        return array
    else:
        return bubbleSort(array)    

n=int(input("enter the size of array: "))
print("Enter the elements of the array: ")
array=[]
for i in range(0,n):
    item = int(input())
    array.append(item)
print("Original Array is : ")   
print(array)
Sort = bubbleSort(array)
print("Sorted array is : ")
print(Sort)
