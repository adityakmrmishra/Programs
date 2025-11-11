class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

class LinkedList:
    def __init__(self):
        self.head=None
        self.tail=None

        
    def append(self,data):
        if self.tail is None:  
            self.head=Node(data)
            self.tail=self.head

        else:
            self.tail.next=Node(data)
            self.tail=self.tail.next
    
    
    def insertAtBeginning(self, new_data):
        new_node = Node(new_data)
        if self.head is None:
            self.head = new_node
        else:
            new_node.next = self.head
            self.head = new_node        


    def traverse_list(self):
        if self.head is None:
            print("list has no element")
            return
        else:    
            while self.head :
                print(self.head.data,end='--> ')
                self.head=self.head.next            
            print("None")



linked_list = LinkedList()

print("slect the operations:")
print("1.Create")
print("2.insert at beginning")
print("3.EXIT")

while True:

    choice = int(input())

    if choice == 1:
        n=int(input('How many elements would you like to add? '))

        for i in range(n):
            data = int(input('Enter data of node:'))
            linked_list.append(data)

        print('The linked list: ', end = '')
        linked_list.traverse_list() 
        

    if choice == 2:
        data = int(input('Enter data of node which you want to insert:'))
        linked_list.insertAtBeginning(data)
        print('The linked list: ', end = '')
        linked_list.traverse_list() 

    elif choice == 3:
            print(exit())

    else:
        print("Invalid choice!")