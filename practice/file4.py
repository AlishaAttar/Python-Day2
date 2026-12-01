class node:
    def __init__(self,value):
        self.data=value
        self.next=None
class linkedlist:
    def __init__(self):
        self.head=None
    def append(self,newnode):
        if self.head==None:
            self.head=newnode
        else:
            temp=self.head
            while temp.next:
                temp=temp.next
            temp.next=newnode
    def insert(self,newnode,pos):
        if pos == 1:
            newnode.next=self.head
            self.head=newnode
        else:  #inseerting from 2nd pos
            p=1
            temp=self.head #traversing
            while(p!=pos-1):   #if node exists
                temp=temp.next  #move to the next node
                p+=1
            newnode.next=temp.next
            temp.next=newnode
    def delete(self,value):
        temp=self.head
        prev=None
        if temp.data==value:    #if the node is found at first pos
            self.head=self.head.next    #changigng the head
        else:
            
            while temp and temp.data!=value:
                prev=temp
                temp=temp.next 
            if temp==None:
                    print("The value dosent exist")
                    return
            prev.next=temp.next
            temp=None
    def print(self):
        print("List elements:")
        temp=self.head
        while(temp):
            print(temp.data,end=" ")
            temp=temp.next
ll=linkedlist()

n1=node(20) 
ll.append(n1)
ll.append(node(30))
ll.append(node(40))
ll.append(node(50))
ll.append(node(60))
ll.append(node(70))
ll.print()
ll.delete(20)
ll.print()
ll.insert(node(10),1)
ll.print()
                               

        
                   
                                             
