class Node:
    def __init__(self, data):
        self.data = data
        self.left = None   
        self.right = None

root = Node("12")
root.right = Node("13")
root.left = Node("8")

if root.left.left is None and root.left.right is None:
    print(root.left.data, "data")


if root.right.right is None and root.right.left is None: 
    print(root.right.data, "data")











