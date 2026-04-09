class Node:
    def __init__(self,data):
        self.data=data
        self.right=None
        self.left=None

def count_leaves(root):
    if root is None:
        return 0
    if root.left is None and root.right is None:
        return 1
    return count_leaves(root.left)+count_leaves(root.right)

root = Node("A")