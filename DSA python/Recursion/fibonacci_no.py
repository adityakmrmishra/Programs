def fibonaci(i):
    if i <= 1:
        return i
    else:    
        return (fibonaci(i-1) + fibonaci(i-2))




fib=[]
n = int(input("Enter an integer N:"))
print("Fibonacci sequence:")
for i in range(n):
    print(fibonaci(i))
    