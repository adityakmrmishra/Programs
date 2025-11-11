def repmiss(array):
    temp=[]
    #assigine 0 to all the indexes in temp arr
    for i in range(len(array)+1):
        temp.append(0)
    # print(temp)  
    #Traverse the given array and increase the value of temp[arr[i]] by one .
    for i in range(len(array)):
        temp[array[i]]+=1
    # print(temp)
    #Then again traverse the substitute array starting from index 1 to N.
    for i in range(len(temp)):  
        #If you find any index value greater than 1 that is repeating element .
        if temp[i] >1:
            print("The repeated no is :",i)
        #If you find any index value = 0 then that is the missing element .
        elif temp[i] == 0 and i>0:
            print("The missing no is :",i)



array = [3,1,2,5,3]
repmiss(array)