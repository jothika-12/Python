class Node:
    def __init__(self,key):
        self.left=None
        self.right=None
        self.val=key

# def printPostorder(root):
#     if root:
#         # printInorder(root.left)

#         # print(root.val)

#         printPostorder(root.left)

#         printPostorder(root.right)

#         print(root.val)

# root=Node(1)
# root.left=Node(2)
# root.right=Node(3)
# root.left.left=Node(4)
# root.left.right=Node(5)
# root.right.right=Node(6)

# printPostorder(root)

# def levelOrderRec(root,level,res):
#     if root is None:
#         return
    
#     if len(res)<=level:
#         res.append([])
    
#     res[level].append(root.val)

#     levelOrderRec(root.left,level+1,res)  # type: ignore
#     levelOrderRec(root.right,level+1,res) # type: ignore

# def levelOrder(root):
#     res=[]
#     levelOrderRec(root,0,res) # type: ignore
#     return res

# if __name__=='__main__':
#     #      5
#     #     / \
#     #   12   13
#     #   /  \    \
#     #  7    14    2
#     # /  \  /  \  / \
#     #17  23 27 3 8  11

#     root=Node(5)
#     root.left=Node(12)
#     root.right=Node(13)

#     root.left.left=Node(7)
#     root.left.right=Node(14)

#     root.right.right=Node(2)

#     root.left.left.left=Node(17)
#     root.left.left.right=Node(23)

#     root.left.right.left=Node(27)
#     root.left.right.right=Node(8)

#     root.right.right.left=Node(8)
#     root.right.right.right=Node(11)

#     res= levelOrder(root) # type: ignore

#     for level in res:
#         print(' '.join(map(str,level)))



# def isLeaf(node):
#     return node.left is None and node.right is None

# def collectLeft(root,res):
#     if root is None or isLeaf(root):
#         return
    
#     res.append(root.val)
#     if root.left:
#         collectLeft(root.left,res)
#     elif root.right:
#         collectLeft(root.right,res)

# def collectLeaves(root,res):
#     if root is None:
#         return
    
#     if isLeaf(root):
#         res.append(root.val)
#         return
    
#     collectLeaves(root.left,res)
#     collectLeaves(root.right,res)

# def collectRight(root,res):
#     if root is None or isLeaf(root):
#         return
    
#     if root.right:
#         collectRight(root.right,res)
#     elif root.left:
#         collectRight(root.left,res)
#     res.append(root.val)

# def boundaryTraversal(root):
#     res=[]
#     if not root:
#         return res
    
#     if not isLeaf(root):
#         res.append(root.val)

#     collectLeft(root.left,res)
#     collectLeaves(root,res)
#     collectRight(root.right,res)


#     return res

# if __name__ == "__main__":
#     # Input Binary tree
#     #            1
#     #         /     \
#     #       2         3
#     #     /   \     /   \
#     #    4     5   6     7
#     #         / \
#     #        8   9

#     root=Node(1)
#     root.left=Node(2)
#     root.right=Node(3)
#     root.left.left=Node(4)
#     root.left.right=Node(5)
#     root.right.left=Node(6)
#     root.right.right=Node(7)
#     root.left.right.left=Node(8)
#     root.left.right.right=Node(9)

#     boundary=boundaryTraversal(root)

#     for x in boundary:
#         print(x,end=" ")


def diagonalRecur(root,level,levelData):
    if root is None:
        return
    
    if level not in levelData:
        levelData[level]=[]
    levelData[level].append(root.val)

    diagonalRecur(root.left,level+1,levelData)
    diagonalRecur(root.right,level,levelData)

def diagonal(root):
    ans=[]

    levelData={}
    diagonalRecur(root,0,levelData)
    level=0

    while level in levelData:
        ans.extend(levelData[level])
        level+=1
    return ans

def printList(v):
    print(" ".join(map(str,v)))

if __name__== "__main__":
    # Create a hard coded tree
    #         8
    #       /   \
    #     3      10
    #    /      /  \
    #   1      6    14
    #         / \   /
    #        4   7 13

    root = Node(8)
    root.left = Node(3)
    root.right = Node(10)
    root.left.left = Node(1)
    root.right.left = Node(6)
    root.right.right = Node(14)
    root.right.right.left = Node(13)
    root.right.left.left = Node(4)
    root.right.left.right = Node(7)

    ans=diagonal(root)
    printList(ans)
