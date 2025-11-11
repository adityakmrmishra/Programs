for i in range(1,5):
    print('')
    for space in range(5-i):
        print(' ',end='')     
    for j in range(0, i):
        print(chr(65+j),end="")
    ch=64    
    for k in range(i-1,0,-1):
        print(chr(ch+k),end="")
        