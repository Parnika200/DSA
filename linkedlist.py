class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

class LinkedList:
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

    def insertt(self,node,pos):
        if pos==1:
            node.next=self.head
            self.head=node
        else:
            temp=self.head
            c=1
            while c!=pos-1:
                temp=temp.next
                c+=1
            node.next=temp.next
            temp.next=node

    def delete(self,pos):
        if pos==1:
            self.head=self.head.next
        else:
            temp=self.head
            c=1
            while temp.next and c!=pos:
                prev=temp
                
                temp=temp.next
                c+=1
            prev.next=temp.next
            temp.next=None
    
    def dis(self):
        temp=self.head
        while temp:
            print(temp.data)
            temp=temp.next

    def reverse(self):
        temp=self.head
        prev=None
        while temp:
            nn=temp.next
            temp.next=prev
            prev=temp
            temp=nn
        self.head=prev

    def middle(self):
        temp=self.head
        c=1
        while temp.next!=None:
            c+=1
            temp=temp.next
        if c%2==0:
            print("even nodes")
        else:
            temp=self.head
            i=0
            mid=c//2
            while i!=mid:
                temp=temp.next
                i+=1
        print(temp.data)

    def concat(self,l):
        temp=self.head
        while temp.next!=None:
            temp=temp.next
        temp.next=l.head
    

l=LinkedList()
l2=LinkedList()
l2.insert(Node(3000))
l.insert(Node(30))

l.insert(Node(40))

l.insert(Node(50))
l.insert(Node(80))
l.insert(Node(90))
l.concat(l2)
l.dis()
