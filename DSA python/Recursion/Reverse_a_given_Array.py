def reverseAGivenArray(arr,i):
    if(i > len(arr) // 2):
        return arr
    reverseAGivenArray(arr,i+1)  
    (arr[i - 1], arr[-i]) =(arr[-i], arr[i - 1])
    return arr



arr = []
n = int(input("Enter total number of elements : "))

for i in range(0, n):
	e = int(input("enter elements one by one:"))
	arr.append(e)
rev= reverseAGivenArray(arr,1)
print(rev)