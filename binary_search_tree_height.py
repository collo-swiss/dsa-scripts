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

    def getHeight(self,root):
        # print("Current root: {}".format(root.data))
        #Write your code here
        if root is None:
            return -1
        else:

            left = self.getHeight(root.left)
            right = self.getHeight(root.right)
            
            if left > right:
                return left + 1
            else:
                return right + 1

# T=int(input())
T = [3,5,2,1,4,6,7]
myTree=Tree()
root=None
for i in T:
    # data=int(input())
    root=myTree.insert(root,i)
height=myTree.getHeight(root)
print(height)       