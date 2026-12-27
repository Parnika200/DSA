class Node:
    def __init__(self,data):
        self.left=None
        self.data=data
        self.right=None

class BST:
    def __init__(self):
        self.root=None

    def insert(self,node):
        if self.root==None:
            self.root=node
            return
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

    def search(self,data):
        temp=self.root
        if data==temp.data:
            print("found")
            return
        while temp:
            if data<temp.data:
                temp=temp.left
                if temp.data==data:
                    print("found")
                    return
                
            else:
                temp=temp.right
                if temp.data==data:
                    print("found")
                    return
        
        print("not found")

def inorder(root):
    if root is None:
        return

    inorder(root.left)
    print(root.data)
    inorder(root.right)

def leaf(root):
    if root is None:
        return 0
    if root.left is None and root.right is None:
        print(root.data)
    leaf(root.left)
    leaf(root.right)

b=BST()
b.insert(Node(70))
b.insert(Node(0))
b.insert(Node(80))
b.insert(Node(7))
b.insert(Node(12))
b.insert(Node(66))
b.insert(Node(90))
leaf(b.root)

        