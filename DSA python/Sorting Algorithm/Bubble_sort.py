def bubbleSort(array):
    for i in range(0,n):
        for j in range(0,n-i-1):
            if array[j]>array[j+1]:
                array[j],array[j+1] = array[j+1],array[j]



n=int(input("enter the size of array: "))
print("Enter the elements of the array: ")
array=[]
for i in range(0,n):
    item = int(input())
    array.append(item)
print(array)
bubbleSort(array)
print("Sorted array is : ")
print(array)
