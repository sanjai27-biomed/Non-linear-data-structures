class Node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None

def preorder(root):
    if root:
        print(root.data,end=" ")
        preorder(root.left)
        preorder(root.right)

root=Node(10)
root.left=Node(5)
root.right=Node(12)
root.left.right=Node(3)
root.left.left=Node(8)
root.right.right=Node(20)


print("Preorder traversal (numbers):")
preorder(root)
print("\n")
