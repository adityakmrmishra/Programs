n=int(input("enter the size of array: "))
print("Enter the elements of the array: ")
array=[]
for i in range(0,n):
    item = int(input())
    array.append(item)
print(array)
element = int(input("Enter the element you want to search:"))
for i in range(0,n):
    if array[i] == element:
        flag = 0
        break
    else:
        flag = 1  
if flag ==0:
    print("element found at location",i)
else:
    print("element not found")    
