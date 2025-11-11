def binarysearch(array,element,lb,ub):
    if lb<ub:
        m=(ub-lb)//2
        if element==array[m]:
           return m
        elif element<array[m]:
            return binarysearch(array,element,lb,m-1)
        elif element>array[m] :  
            return binarysearch(array,element,m+1,ub)
        else:
            return  -1 


n=int(input("enter the size of array: "))
print("Enter the elements of the array: ")
array=[]
for i in range(0,n):
    item = int(input())
    array.append(item)
print(array)
element = int(input("Enter the element you want to search:"))
pos =binarysearch(array,element,0,n-1)
if pos!=-1:
    print("element fount at location",pos)
else: 
    print("element not  found")  
