class Node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None

class BST:
    def __init__(self):
        self.root=None

    def insert(self,node):
        if self.root==None:
            self.root=node
            return
        else:
            temp=self.root
            while True:
               
                if node.data<temp.data:
                    if temp.left==None:
                        temp.left=node
                        return
                    else:
                        temp=temp.left
                else:
                    if temp.right==None:
                        temp.right=node
                        return
                    else:
                        temp=temp.right

def inorder(root):
    if root==None:
        return

    inorder(root.left)
    print(root.data)
    inorder(root.right)

b=BST()
b.insert(Node(20))

b.insert(Node(0))

b.insert(Node(80))

b.insert(Node(99))

b.insert(Node(11))

inorder(b.root)