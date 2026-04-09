class Node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None

def postorder(root):
    if root:
        postorder(root.left)
        postorder(root.right)
        print(root.data,end=" ")

root=Node(9)
root.left=Node(4)
root.right=Node(12)
root.left.right=Node(2)
root.left.left=Node(7)
root.right.right=Node(15)

print("Postorder traversal (numbers):")
postorder(root)
print("\n")