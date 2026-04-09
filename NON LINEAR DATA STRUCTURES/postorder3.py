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

root=Node(10)
root.left=Node(5)
root.right=Node(12)
root.left.right=Node(3)
root.left.left=Node(8)
root.right.right=Node(20)

print("Postorder traversal (numbers):")
postorder(root)
print("\n")