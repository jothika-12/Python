# class Node:
#     def __init__(self,key):
#         self.left=None
#         self.right=None
#         self.key=key

class Node:
    def __init__(self ,d):
        self.data=d
        self.left=None
        self.right=None

firstNode=Node(2)
secondNode=Node(3)
thirdNode=Node(4)
fourthNode=Node(5)

firstNode.left=secondNode
firstNode.right=thirdNode
secondNode.left=fourthNode
