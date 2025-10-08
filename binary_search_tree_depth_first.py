import sys

class Node:
    def __init__(self,data):
        self.right=self.left=None
        self.data = data
class Tree:
    def insert(self,root,data):
        if root==None:
            return Node(data)
        else:
            if data<=root.data:
                cur=self.insert(root.left,data)
                root.left=cur
            else:
                cur=self.insert(root.right,data)
                root.right=cur
        return root

    def levelOrder(self,root):
        #Write your code here
        if root:
            print(root.data, end=" ")
            if root.left is not None:
                self.levelOrder(root.left)
            if root.right is not None:
                self.levelOrder(root.right)

        # print (res)

# T=int(input())
T = [3,5,4,7,2,1]
myTree=Tree()
root=None
for i in T:
    # data=int(input())
    root=myTree.insert(root,i)
myTree.levelOrder(root)
