class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None
        self._size = 0

    def is_empty(self):
        return self.root is None

    def insert(self, data):
        if self.is_empty():
            self.root = Node(data)
            self._size += 1
        else:
            self._insert(self.root, data)

    def _insert(self, current, data):
        if data < current.data:
            if current.left is None:
                current.left = Node(data)
                self._size += 1
            else:
                self._insert(current.left, data)
        elif data > current.data:
            if current.right is None:
                current.right = Node(data)
                self._size += 1
            else:
                self._insert(current.right, data)

    def search(self, key):
        current = self.root
        while current:
            if key == current.data:
                return True
            elif key < current.data:
                current = current.left
            else:
                current = current.right
        return False

    def delete(self, key):
        if self.search(key):
            self.root = self._delete(self.root, key)
            self._size -= 1

    def _delete(self, current, key):
        if current is None:
            return None
        if key < current.data:
            current.left = self._delete(current.left, key)
        elif key > current.data:
            current.right = self._delete(current.right, key)
        else:
            # Case 1 & 2: Node has 0 or 1 child
            if current.left is None:
                return current.right
            if current.right is None:
                return current.left
            # Case 3: Node has 2 children (replace with smallest value in right subtree)
            min_larger_node = self._find_min(current.right)
            current.data = min_larger_node.data
            current.right = self._delete(current.right, min_larger_node.data)
        return current

    def _find_min(self, current):
        while current.left:
            current = current.left
        return current

    def size(self):
        return self._size

    def clear(self):
        self.root = None
        self._size = 0

    def display(self):
        if self.is_empty():
            print("BST is empty")
            return
        elements = []
        self._inorder(self.root, elements)
        print("Inorder (Sorted) -> " + " -> ".join(elements))

    def _inorder(self, current, elements):
        if current:
            self._inorder(current.left, elements)
            elements.append(str(current.data))
            self._inorder(current.right, elements)


# --- Simple Usage ---
bst = BST()
bst.insert(50)
bst.insert(30)
bst.insert(70)
bst.insert(20)
bst.insert(40)

bst.display()                       # Inorder (Sorted) -> 20 -> 30 -> 40 -> 50 -> 70
print("Size:", bst.size())          # Size: 5
print("Search 40:", bst.search(40)) # Search 40: True

bst.delete(30)
bst.display()                       # Inorder (Sorted) -> 20 -> 40 -> 50 -> 70

bst.clear()
bst.display()                       # BST is empty
