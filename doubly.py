class Node:
    def __init__(self,data):
        self.prev=None
        self.data=data
        self.next=None

class Doubly:
    def __init__(self):
        self.head=None

    def insert(self,node):
        if self.head==None:
            self.head=node
            
        else:
            temp=self.head
            while temp.next!=None:
                temp=temp.next
            temp.next=node
            node.prev=temp

    def reverse(self):
        temp=self.head
        while temp.next!=None:
            temp=temp.next

        while temp.prev!=None:
            print(temp.data)
            temp=temp.prev

    def insert2(self,node,pos):
        if pos==1:
            node.next=self.head
            self.head.prev=node
            self.head=node
        else:
            c=1
            temp=self.head
            while c!=pos-1:
                temp=temp.next
                c+=1
            node.next=temp.next
            node.prev=temp
            temp.next.prev=node
            temp.next=node


    def delete(self,pos):
        if pos==1:
            self.head=self.head.next
        else:
            c=1
            temp=self.head
            while c!=pos:
                prev=temp
                temp=temp.next
                c+=1
            prev.next=temp.next
            temp.next.prev=prev
            temp.next=None
            temp.prev=None


    def dis(self):
        temp=self.head
        while temp:
            print(temp.data)
            temp=temp.next

d=Doubly()
d.insert(Node(30))
d.insert(Node(40))
d.insert(Node(50))
d.insert(Node(60))
d.delete(2)
d.dis()
        