class Node:
    def __init__(self,data,p):
        self.data=data
        self.p=p
        self.next=None

class Priority:
    def __init__(self):
        self.front=None

    def insert(self,node):
        if self.front==None:
            self.front=node
            return
        if node.p<self.front.p:
            node.next=self.front
            self.front=node
            return
        else:
            temp=self.front
            while temp.next and temp.next.p<node.p:
                temp=temp.next
            node.next=temp.next
            temp.next=node

    def dis(self):
        temp=self.front
        while(temp):
            print(temp.data)
            temp=temp.next

p=Priority()
p.insert(Node(30,1))
p.insert(Node(40,2))
p.insert(Node(0,0))
p.insert(Node(40,9))  
p.insert(Node(90,5))  
p.dis()
        