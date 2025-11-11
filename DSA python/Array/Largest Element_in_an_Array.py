arr=[2,4,34,22,5]

# Ist method
arr.sort()
print("Largerst element in the given array is :", arr[-1])

# 2nd method
max= arr[0]
for i in range(len(arr)):
    if max < arr[i] :
        max = arr[i]

print("Largerst element in the given array is :", max)        