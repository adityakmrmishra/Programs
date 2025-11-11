stack=[]

def push_item():
    if len(stack)==n:
        print("stack is full")
    else:    
     item=input("Enter the element you want to push:")
     stack.append(item)
     print(" Item is pushed into stack ")

def pop_item():
    if not stack:
        print("No elements is present in stack!")
    else:
        element=stack.pop()
        print("Element poped out is : ",element ) 


n=int(input("enter the number of elements you want to push: "))
while True:
    print("slect the operations:")
    print("1.PUSH" )
    print("2.POP" )
    print("3.print stack")
    print("4.EXIT" )
    choice=int(input())
    if choice==1:
        push_item()
    elif choice==2:
        pop_item()
    elif choice==3:
        print(stack)
    elif choice==4:
        print(exit())    
    else:
        print("Invalid choice!")            
