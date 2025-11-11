

# count the digits of a number
def count(n):
    count = 0
    num=n
    while(num>0):
        num=num//10
        count+=1
    return count    


# reversing given number
    

def reverse(x):
    temp = abs(x)
    rev = 0
    while temp>0:
        rem = temp%10
        rev = rev*10+rem
        temp=temp//10
    
    if x<0:
            return -abs(rev)
    else:
            return rev

# check whether given no. is palindrome or not
def palindrome(n):
    rem=0
    rev=0
    while(n!=0):
        rem=n%10
        rev=rev*10+rem
        n//=10
    if(rev==n):
        print("It is palindrome number")
    else:
        print("It is  not a palindrome number")


# gcd
def gcd(a, b):
    if a == 0:
        return b
 
    return gcd(b % a, a)

# Armstrong no.
def Armstrong(n):
    rem=0
    sum=0
    num=n
    c=count(n)
    while(num!=0):
        rem=num%10
        sum=sum+(rem**c)
        num//=10 
    if n == sum:
        print(n,"is an Armstrong number")
    else:
        print(n,"is not an Armstrong number")

# Print all Divisors of a given Number
def divisor(num):
    print("Divisors of {} are:".format(num))
    for i in range(1,num+1):
        if(num%i==0):
            print(i,end=" ")
            
# Check if a number is prime or not
def prime(num):
    n=num//2
    p=0
    for i in range(1,n):
        if(num%i==0):
            p=1
            print("{} is not  prime".format(num))
            break
    if(p==0):
        print("{} is prime".format(num))

n = 1221
neg = 1000
# count the digits of a number
print("Number of digits in ", n ," is ",count(n))

# reversing given number
print("Number ", neg ,"after reverse is ",reverse(neg))

# check whether given no. is palindrome or not
palindrome(n)

# gcd
a = 10
b = 15
print("gcd(", a, ",", b, ") = ", gcd(a, b))


# Armstrong no.
c=1634

#can use below code if you dont want to use count fnction for getting length of given no.
# my_str = str(c)
# t=len(my_str)#for getting length of no.
# Armstrong(c,t)
Armstrong(c)


# Print all Divisors of a given Number
divisor(97)

# Check if a number is prime or not
print()
prime(3)