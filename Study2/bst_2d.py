
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BST:

    def __init__(self):
        self.root = None

    # 1. CREATION / INSERTION
    def insert(self, data):
        new_node = Node(data)

        if self.root is None:
            self.root = new_node
            return

        temp = self.root

        while True:
            if data < temp.data:
                if temp.left is None:
                    temp.left = new_node
                    return
                temp = temp.left

            elif data > temp.data:
                if temp.right is None:
                    temp.right = new_node
                    return
                temp = temp.right

            else:
                print("Duplicate value not allowed")
                return

    # 2. SEARCHING
    def search(self, key):
        temp = self.root

        while temp is not None:
            if temp.data == key:
                return True

            elif key < temp.data:
                temp = temp.left

            else:
                temp = temp.right

        return False

    # 3. FIND MINIMUM NODE
    def find_min_node(self, node):
        while node.left is not None:
            node = node.left

        return node

    # 4. DELETION
    def delete(self, key):
        self.root = self._delete(self.root, key)

    def _delete(self, root, key):
        if root is None:
            return None

        if key < root.data:
            root.left = self._delete(root.left, key)

        elif key > root.data:
            root.right = self._delete(root.right, key)

        else:
            # Case 1: No child
            if root.left is None and root.right is None:
                return None

            # Case 2: One child
            elif root.left is None:
                return root.right

            elif root.right is None:
                return root.left

            # Case 3: Two children
            else:
                temp = self.find_min_node(root.right)
                root.data = temp.data
                root.right = self._delete(
                    root.right, temp.data
                )

        return root

    # 5. INORDER
    def inorder(self):
        self._inorder(self.root)
        print()

    def _inorder(self, root):
        if root is not None:
            self._inorder(root.left)
            print(root.data, end=" ")
            self._inorder(root.right)

    # 6. PREORDER
    def preorder(self):
        self._preorder(self.root)
        print()

    def _preorder(self, root):
        if root is not None:
            print(root.data, end=" ")
            self._preorder(root.left)
            self._preorder(root.right)

    # 7. POSTORDER
    def postorder(self):
        self._postorder(self.root)
        print()

    def _postorder(self, root):
        if root is not None:
            self._postorder(root.left)
            self._postorder(root.right)
            print(root.data, end=" ")

    # 8. MINIMUM
    def minimum(self):
        if self.root is None:
            return None

        return self.find_min_node(self.root).data

    # 9. MAXIMUM
    def maximum(self):
        temp = self.root

        if temp is None:
            return None

        while temp.right is not None:
            temp = temp.right

        return temp.data

    # 10. COUNT TOTAL NODES
    def count_nodes(self):
        return self._count_nodes(self.root)

    def _count_nodes(self, root):
        if root is None:
            return 0

        return (1 + self._count_nodes(root.left)
                  + self._count_nodes(root.right))

    # 11. LEVEL ORDER TRAVERSAL
    def level_order(self):
        if self.root is None:
            return

        class QNode:
            def __init__(self, data):
                self.data = data
                self.next = None

        front = QNode(self.root)
        rear = front

        while front is not None:
            current = front.data
            print(current.data, end=" ")

            if current.left is not None:
                rear.next = QNode(current.left)
                rear = rear.next

            if current.right is not None:
                rear.next = QNode(current.right)
                rear = rear.next

            front = front.next

        print()


# MAIN PROGRAM

tree = BST()

# Creation / Insertion
tree.insert(50)
tree.insert(30)
tree.insert(70)
tree.insert(20)
tree.insert(40)
tree.insert(60)
tree.insert(80)

# Searching
print("Search 40:", tree.search(40))

# Insertion
tree.insert(90)

# Traversals
print("Inorder:")
tree.inorder()

print("Preorder:")
tree.preorder()

print("Postorder:")
tree.postorder()

print("Level Order:")
tree.level_order()

# Minimum and Maximum
print("Minimum:", tree.minimum())
print("Maximum:", tree.maximum())

# Count Nodes
print("Total Nodes:", tree.count_nodes())

# Deletion
tree.delete(30)

print("After Deletion:")
tree.inorder()
