arr=[1 ,0 ,2 ,3 ,0 ,4 ,0 ,1]
# print(arr)
temp=[]
z=0
for i in range(0,len(arr)):
    if arr[i] !=0:
        temp.append(arr[i])
        z+=1        

while(z < len(arr)):
    temp.append(0)
    z+=1

print(temp)