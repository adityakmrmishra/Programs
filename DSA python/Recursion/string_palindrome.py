# x =  "ABCDCBA"
# a=x[::-1]
# # print(a)

# if(x==a):
#     print("Palindrome")
# else:
#     print(" Not Palindrome")



def palindrome(s,index):
    if(index > len(s) // 2):
        return True   
    r = palindrome(s,index + 1)
    if(r == False): 
        return False
    if(s[index - 1] == s[-index]):
        return True
    return False


s="ABCCBA"
p = palindrome(s,1)
print(p)