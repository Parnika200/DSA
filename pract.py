class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

class Stack:
    def __init__(self):
        self.top=None

    def push(self,node):
        if self.top==None:
            self.top=node
        else:
            node.next=self.top
            self.top=node

    def see(self):
        temp=self.top
        while temp:
            print(temp.data)
            temp=temp.next
    

s=Stack()
s.push(Node(10))
s.push(Node(20))
s.push(Node(30))
s.push(Node(40))
s.see()
