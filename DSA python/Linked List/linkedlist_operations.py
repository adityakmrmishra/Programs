class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

        # Insert at the beginning

    def insertAtBeginning(self, new_data):
        new_node = Node(new_data)
        if self.head is None:
            self.head = new_node
        else:
            new_node.next = self.head
            self.head = new_node

      # Insert at the end
    def insertAtEnd(self, new_data):
        new_node = Node(new_data)

        if self.head is None:
            self.head = new_node
            # return

        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node

        # self.tail.next = new_node
    # delete At begin
    # def deleteAtbegin(self):
    #     if self.head is None:
    #         print('list is empty')

    #     else:
    #         temp = self.head
    #         self.head = self.head.next
    #         temp=None
    def deleteNode(self, position):

        if self.head is None:
            return

        temp = self.head

        if position == 0:
            self.head = temp.next
            temp = None
            return

        # Find the key to be deleted
        for i in range(position - 1):
            temp = temp.next
            if temp is None:
                break

        # If the key is not present
        if temp is None:
            return

        if temp.next is None:
            return

        next = temp.next.next

        temp.next = None

        temp.next = next

     # Search an element
    def search(self, item):

        # current = self.head
        pos = 0
        while self.head is not None:
            if self.head.data == item:
                return True,

            self.head = self.head.next
            pos += 1

        return False

    def traverse_list(self):
        if self.head is None:
            print("list has no element")
            return
        else:
            while self.head:
                print(self.head.data, end='--> ')
                self.head = self.head.next


linked_list = LinkedList()

print("slect the operations:")
print("1.insert at beginning")
print("2.insert at end ")
print("3.search an item in linked list")
print("4.traverse linked list ")
print("5.Delete at beginning from linked list ")
print("6.EXIT")

while True:

    choice = int(input())

    if choice == 1:
        data = int(input('Enter data of node which you want to insert:'))
        linked_list.insertAtBeginning(data)

    elif choice == 2:
        data = (input('Enter data of node which you want to insert:'))
        linked_list.insertAtEnd(data)

    elif choice == 3:
        item = int(input('Enter data of node which you want to search:'))
        if linked_list.search(item):
            print('item found')
        else:
            print('item not found')

    elif choice == 4:
        print('The linked list: ', end='')
        linked_list.traverse_list()

    elif choice == 5:
        position = (input('Enter position of node which you want to delete:'))
        linked_list.deleteNode(position)

    elif choice == 6:
        print(exit())

    else:
        print("Invalid choice!")
