from collections import Counter


arr = [1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 4, 5, 5]
# c= Counter(arr).most_common(1)
h= Counter(arr).most_common(1)[0][0]
print("Most frequent number is : ",h)

l=c= Counter(arr).most_common()[-1][0]
print("The lowest occurring element is : ",l)