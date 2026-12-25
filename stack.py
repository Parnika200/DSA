class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

class Queue:
    def __init__(self):
        self.front=None
        self.rear=None

    def delete(self):
        if self.isempty():
            return None
        temp=self.front
        
        self.front=self.front.next
        temp.next=None
        return temp.data

    def isempty(self):
        return self.front is None
    
    def insert(self,node):
        if self.front==None:
            self.front=self.rear=node
        else:
            self.rear.next=node
            self.rear=node

    def see(self):
        temp=self.front
        while temp:
            print(temp.data)
            temp=temp.next


class Stack:
    def __init__(self):
        self.top=None

    def isempty(self):
        return self.top is None

    def insert(self,node):
            node.next=self.top
            self.top=node

    def see(self):
         temp=self.top
         while temp:
              print(temp.data)
              temp=temp.next

    def pop(self):
        if self.isempty():
            return None
        temp=self.top
        self.top=self.top.next
        temp.next=None
        return temp.data

def reverse(s2):
        s3=Stack()
        q=Queue()
        while not s2.isempty():
            q.insert(Node(s2.pop()))
        while not q.isempty():
            s3.insert(Node(q.delete()))
        return s3



s=Stack()
s.insert(Node(20))
s.insert(Node(30))
s.insert(Node(40))
s.insert(Node(50))

s33=reverse(s)
s33.see()