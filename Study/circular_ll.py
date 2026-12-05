class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class CircularLinkedList:
    def __init__(self):
        self.head = None
        self._size = 0

    def is_empty(self):
        return self.head is None

    def insert_front(self, data):
        new_node = Node(data)
        if self.is_empty():
            self.head = new_node
            new_node.next = self.head
        else:
            current = self.head
            while current.next != self.head:
                current = current.next
            new_node.next = self.head
            current.next = new_node
            self.head = new_node
        self._size += 1

    def insert_end(self, data):
        new_node = Node(data)
        if self.is_empty():
            self.head = new_node
            new_node.next = self.head
        else:
            current = self.head
            while current.next != self.head:
                current = current.next
            current.next = new_node
            new_node.next = self.head
        self._size += 1

    def delete(self, key):
        if self.is_empty():
            return None
        current = self.head
        prev = None
        while True:
            if current.data == key:
                if prev:
                    prev.next = current.next
                else:
                    if current.next == self.head:
                        self.head = None
                    else:
                        tail = self.head
                        while tail.next != self.head:
                            tail = tail.next
                        self.head = current.next
                        tail.next = self.head
                self._size -= 1
                return current.data
            prev = current
            current = current.next
            if current == self.head:
                break
        return None

    def search(self, key):
        if self.is_empty():
            return False
        current = self.head
        while True:
            if current.data == key:
                return True
            current = current.next
            if current == self.head:
                break
        return False

    def size(self):
        return self._size

    def clear(self):
        self.head = None
        self._size = 0

    def display(self):
        if self.is_empty():
            print("Circular Linked List is empty")
            return
        current = self.head
        elements = []
        while True:
            elements.append(str(current.data))
            current = current.next
            if current == self.head:
                break
        print("Head -> " + " -> ".join(elements) + " -> (Back to Head)")


# --- Simple Usage ---
cll = CircularLinkedList()
cll.insert_end(10)
cll.insert_end(20)
cll.insert_front(5)
cll.display()                    # Head -> 5 -> 10 -> 20 -> (Back to Head)
cll.delete(5)
cll.display()                    # Head -> 10 -> 20 -> (Back to Head)
