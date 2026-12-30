class Node:
    def __init__(self,data,pr):
        self.data=data
        self.pr=pr
        self.next=None

class Queue:
    def __init__(self):
        self.front=None
    def insert(self,node):
        if self.front==None:
            self.front=node
        elif node.pr<self.front.pr:
            node.next=self.front
            self.front=node
        else:
            temp=self.front
            while temp.next and temp.next.pr<=node.pr:
                temp=temp.next
            node.next=temp.next
            temp.next=node

    def dis(self):
        temp=self.front
        while temp:
            print(temp.data)
            temp=temp.next

p=Queue()
p.insert(Node(10,1))
p.insert(Node(100,0))
p.insert(Node(20,9))
p.insert(Node(7,7))
p.dis()
        