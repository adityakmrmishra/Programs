def check(arr):
    checks=0
    if len(arr)<=1:
        return True
    for i in range(0,len(arr)-1):
        for j in range(1,len(arr)-1):
            if arr[j] < arr[i]:
                return False
        
    return True             


print("The given arry is sorted array:",check([1,6,3,4,5]))



#Remove duplicates from the given array
arr = [2,2,3,4,3,5,4,6,5,7,6,8,7]
arr2=list(set(arr))
arr2.sort() 
print(arr2)





# Given an integer array nums sorted in non-decreasing order, remove the duplicates in-place such that each unique element appears only once. The relative order of the elements should be kept the same.

# Since it is impossible to change the length of the array in some languages, you must instead have the result be placed in the first part of the array nums. More formally, if there are k elements after removing the duplicates, then the first k elements of nums should hold the final result. It does not matter what you leave beyond the first k elements.

# Return k after placing the final result in the first k slots of nums.

# Do not allocate extra space for another array. You must do this by modifying the input array in-place with O(1) extra memory.
def removeDuplicates(nums):
        m=list(set(nums))
        m.sort()
        for i in range(len(m)):
            nums[i]=m[i]
        return len(list(set(nums)))

print(removeDuplicates(nums=[2,2,3,4,3,5,4,6,5,7,6,8,7]))        