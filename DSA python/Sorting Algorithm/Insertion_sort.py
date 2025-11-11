def insertionSort(array):
    for i in range(1,len(array)):
            key=array[i]
            j=i-1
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
print(array)
insertionSort(array)
print("Sorted array is : ")
print(array)