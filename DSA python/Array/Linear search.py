arr=[2,3,43,6,78,4,1]
p=0
check=0
item=43
for i in range(len(arr)):
    if item == arr[i]:
        p=i
        check=1
if check == 1:
    print("Item present at pos :",p) 
else:
    print("Item not present at pos") 