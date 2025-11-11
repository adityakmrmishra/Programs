def Union(arr1, arr2):
    arr=[]
    #method1
    # return set(arr1).intersection(arr2)
    #method2
    # return [value for value in arr1 if value in arr2]
    #method3
    # return list(set(arr1) & set(arr2))
    #method4
    for i in range(0,len(arr1)-1):
        for j in range(0,len(arr2)-1):
            if arr1[i] == arr2[j]:
                arr.append(arr1[i])

    return arr        
    

arr1 = [2,3,6,1,12,13,14]
arr2 = [2,3,12,13,6,4,5,7,8]
print(Union(arr1, arr2))