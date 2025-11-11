def selectionSort(array):
    for i in range(0, len(array)):
        min=i
        for j in range(i+1, len(array)):
            if array[j]<array[min]:
                min=j
        array[i],array[min] = array[min],array[i]
        
n=int(input("enter the size of array: "))
print("Enter the elements of the array: ")
array=[]
for i in range(0,n):
    item = int(input())
    array.append(item)
print(array)
selectionSort(array)
print("Sorted array is : ")
print(array)