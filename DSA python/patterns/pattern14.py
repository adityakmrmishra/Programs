ASCII_of_A = 65;
for i in range(0,7):
    print('')
    for j  in range(0,i):
        print(chr(ASCII_of_A+j) , end=' ')
for i in range(7,0,-1):
    print('')
    for j  in range(0,i):
        print(chr(ASCII_of_A+j) , end=' ')


