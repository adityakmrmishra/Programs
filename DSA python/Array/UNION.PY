def Union(arr1, arr2):
    # final_list = list(set(arr1) | set(arr2))
    final_arr = list(set().union(arr1, arr2))
    return final_arr

arr1 = [2,3,6,1,12,13,14]
arr2 = [2,3,5,6,4,5,7,8]
print(Union(arr1, arr2))