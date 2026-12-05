
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# Insert in BST
def insert(root, value):

    if root is None:
        return Node(value)

    if value < root.data:
        root.left = insert(root.left, value)

    elif value > root.data:
        root.right = insert(root.right, value)

    return root


# Inorder: Left, Root, Right
def inorder(root):

    if root is not None:
        inorder(root.left)
        print(root.data, end=" ")
        inorder(root.right)


# Preorder: Root, Left, Right
def preorder(root):

    if root is not None:
        print(root.data, end=" ")
        preorder(root.left)
        preorder(root.right)


# Postorder: Left, Right, Root
def postorder(root):

    if root is not None:
        postorder(root.left)
        postorder(root.right)
        print(root.data, end=" ")


# Main program
root = None

values = [50, 30, 70, 20, 40, 60, 80]

for value in values:
    root = insert(root, value)

print("Inorder Traversal:")
inorder(root)

print("\nPreorder Traversal:")
preorder(root)

print("\nPostorder Traversal:")
postorder(root)
