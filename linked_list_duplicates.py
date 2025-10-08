class Node:
    def __init__(self,data):
        self.data = data
        self.next = None 
class Solution: 
    def insert(self,head,data):
            p = Node(data)           
            if head==None:
                head=p
            elif head.next==None:
                head.next=p
            else:
                start=head
                while(start.next!=None):
                    start=start.next
                start.next=p
            return head  
    def display(self,head):
        current = head
        while current:
            print(current.data,end=' ')
            current = current.next

    def removeDuplicates(self,head):
        #Write your code here
        current = head
        print("1. current: {}".format(current.data))
        
        while current:
            if current.next != None:
                next_node = current.next
                
                if current.data == next_node.data:
                    print("2. current data: {} matches next data: {}".format(current.data, next_node.data))
                    current.next = next_node.next
                    self.removeDuplicates(current)
                    # print("3. new next is: {} from old next: {}".format(next_node.next, current.next))
                    
                current = current.next
            else:
                return head
        return head

mylist= Solution()
# T=int(input())
T = [7,1,1,1,1,1,1,1]
head=None
for data in T:
    # data=int(input())
    head=mylist.insert(head,data)    
print("Full list: {}".format(mylist.display(head)))
head=mylist.removeDuplicates(head)
mylist.display(head); 