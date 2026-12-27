class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

class Circuler:
    def __init__(self):
        self.head=None

    def insert(self,node):
        if self.head==None:
            self.head=node
            node.next=self.head
        else:
            temp=self.head
            while temp.next!=self.head:
                temp=temp.next
            temp.next=node
            node.next=self.head

    def insert2(self,node,pos):
        if pos==1:
            temp=self.head
            while temp.next!=self.head:
                temp=temp.next

            node.next=self.head
            self.head=node
            temp.next=self.head
        else:
            c=1
            temp=self.head
            while c!=pos-1:
                temp=temp.next
                c+=1
            node.next=temp.next
            temp.next=node

    def see(self):
        temp=self.head
        while temp:
            print(temp.data)
            temp=temp.next
            if temp==self.head:
                break

    def delete(self,pos):
        if pos==1:
            temp=self.head
            while temp.next!=self.head:
                temp=temp.next
            self.head=self.head.next
            temp.next=self.head
        else:
            c=1
            temp=self.head
            prev=None
            while c!=pos-1:
                prev=temp
                temp=temp.next
                c+=1
            prev.next=temp.next
            temp.next=None

    def reverse(self):
        prev=None
        temp=self.head
        while temp.next!=self.head:
            nn=temp.next
            temp.next=prev
            prev=temp
            temp=nn
        self.head.next=prev
        self.head=prev

c=Circuler()
c.insert(Node(10))
c.insert(Node(20))
c.insert(Node(30))
c.reverse()
c.see()