# #	Right Rotate an array by one place

arr=[1,2,3,4,5]
temp=[]
n= len(arr)
temp.append(arr[n-1])
for i in range(0,n-1):
    temp.append(arr[i])
    # print(temp)
print("Array after right rotation by one place: ");      
print(temp)
print()


#for more than one place
# Right rotate an array by D places
arr = [1, 2, 3, 4, 5];     
#n determine the number of times an array should be rotated    
n = 1;    

print("Original array: ");    
for i in range(0, len(arr)):    
    print(arr[i],end=" ")   

for i in range(0, n):    
        
    last = arr[len(arr)-1];    
    for j in range(len(arr)-1,-1,-1):    
            
        arr[j] = arr[j-1];   
        # print(arr)
            
    
    arr[0] = last;
    # print()    
    # print(arr)
    # print()
print();    

print("Array after right rotation: ");    
for i in range(0, len(arr)):    
    print(arr[i],end=" ")    




    