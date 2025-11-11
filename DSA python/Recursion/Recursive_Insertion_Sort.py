def insertionSort(array,len):
    if len <=1:
        return
    insertionSort(array,len-1)    
    key=array[len-1]
    j=len-2
    while j>=0 and  key<array[j]:
        array[j+1]=array[j]
        j=j-1
    array[j+1]= key     


n=int(input("enter the size of array: "))
print("Enter the elements of the array: ")
array=[]
for i in range(0,n):
    item = int(input())
    array.append(item)
print("Original Array is : ")   
print(array)
insertionSort(array ,len(array))
print("Sorted array is : ")
print(array)