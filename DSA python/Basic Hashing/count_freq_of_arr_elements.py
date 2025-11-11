import collections

def CountFrequency(arr):
    return collections.Counter(arr)



arr = [1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 4, 5, 5]
freq = CountFrequency(arr)
for (key, value) in freq.items():
    print (key, " -> ", value)  


# c= collections.Counter({'red': 4, 'blue': 2})
# print(list(c.elements()))
# c=collections.Counter('eeeabracadabra').most_common(3)
# print(c)