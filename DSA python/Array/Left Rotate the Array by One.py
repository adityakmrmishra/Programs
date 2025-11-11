#	Left Rotate an array by one place

arr=[1,2,3,4,5,6]
temp=[]
n= len(arr)
for i in range(1,n-1):
    temp.append(arr[i])
temp.append(arr[0])
print(temp)

# Left rotate an array by D places
arr = [1, 2, 3, 4, 5,6,7];     
#n determine the number of times an array should be rotated    
n = 2;    

print("Original array: ");    
for i in range(0, len(arr)):    
    print(arr[i],end=" ")   

for i in range(0, n):    
        
    first = arr[0];    
    for j in range(0, len(arr)-1):    
            
        arr[j] = arr[j+1];   
        # print(arr)
            
    
    arr[len(arr)-1] = first;
    # print()    
    # print(arr)
    # print()
print();    

print("Array after left rotation: ");    
for i in range(0, len(arr)):    
    print(arr[i],end=" ")    