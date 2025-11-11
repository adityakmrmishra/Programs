def longSubarray(arr,k,n):
    mydict = dict()
    sum=0
    maxlen=0
    for i in range(n):
        sum+=arr[i]


        if sum == k:
            maxlen = i + 1
            # print(maxlen)
        elif (sum - k) in mydict:
            # print(i)
            maxlen = max(maxlen, i - mydict[sum - k])
            # print(mydict[sum - k])
            # print(maxlen)

        if sum not in mydict:
            mydict[sum] = i    
            print(mydict)

    return maxlen





arr=[10, 5, 2, 7, 1, 9]
k=15
n=len(arr)

print(longSubarray(arr,k,n))


