#Trees are non-linear data structures that represent nodes connected by edges. Each tree consists of a root node as the Parent node, and the left node and right node as Child nodes.




class Node:
    def __init__(self,info):
        self.left=None
        self.right=None
        self.info=info

    def insert(self,info):
        if info < self.info:
            if self.left is None:
                self.left = Node(info)    
            else:
                self.left.insert(info)
        elif info > self.info:            
            if self.right is None:
                self.right = Node(info)    
            else:
                self.right.insert(info)
        else:
            self.info = info
#There are three ways which we use to traverse a tree.
# In-order Traversal
# Pre-order Traversal
# Post-order Traversal


    def inOrder(self):
        if self.left:
            self.left.inOrder()
        print( self.info,end=' ' )
        if self.right:
            self.right.inOrder()
    def preOrder(self):
        print( self.info,end=' ' )
        if self.left:
            self.left.preOrder()
        if self.right:
            self.right.preOrder()
    def postOrder(self):
        if self.left:
            self.left.postOrder()
        if self.right:
            self.right.postOrder()
        print( self.info,end=' ' )    
    # def inorderTraversal(self, root):
    #     res = []
    #     if root:
    #         res = self.inorderTraversal(root.left)
    #         print( res,end=' ' )
    #         res.append(root.info)
    #         print( res,end=' ' )
    #         res = res + self.inorderTraversal(root.right)
    #         print( res )

    #     return res


root=Node(23)
root.insert(14)
root.insert(20)
root.insert(29)
root.insert(26)
root.insert(2)
root.insert(30)

# print(root.inorderTraversal(root))    


print("INORDER TRAVERSAL")
root.inOrder()
print()
print("PREORDER TRAVERSAL")
root.preOrder()
print()
print("POSTORDER TRAVERSAL")
root.postOrder()