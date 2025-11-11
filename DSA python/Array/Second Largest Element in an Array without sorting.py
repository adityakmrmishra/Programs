arr=[2,4,34,22,5]
max=arr[1]
min=arr[0]
for i in range(2,len(arr)):
    if max < arr[i]:
        min =max 
        max = arr[i]
    elif arr[i]> min and max >arr[i]:
        min = arr[i]    
    elif max == min and min !=arr[i]: 
        min = arr[i]  

print("Largerst element in the given array is :", max) 
print("Sceond Largerst element in the given array is :", min) 







# def findLargest(arr):
#     secondLargest = 0
#     largest = min(arr)
 
#     for i in range(len(arr)):
#         if arr[i] > largest:
#             secondLargest = largest
#             largest = arr[i]
#         else:
#             secondLargest = max(secondLargest, arr[i])
#             # print(max(3, 5))
 
#     # Returning second largest element
#     return secondLargest
 
 
# # Calling above method over this array set
# print(findLargest([10, 20, 4, 45, 99]))