class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def is_empty(self):
        return self.head is None

    def insert_front(self, data):
        new_node = Node(data)
        if self.is_empty():
            self.head = self.tail = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
        self._size += 1

    def insert_end(self, data):
        new_node = Node(data)
        if self.is_empty():
            self.head = self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
        self._size += 1

    def delete(self, key):
        current = self.head
        while current:
            if current.data == key:
                if current.prev:
                    current.prev.next = current.next
                else:
                    self.head = current.next
                if current.next:
                    current.next.prev = current.prev
                else:
                    self.tail = current.prev
                self._size -= 1
                return current.data
            current = current.next
        return None

    def search(self, key):
        current = self.head
        while current:
            if current.data == key:
                return True
            current = current.next
        return False

    def size(self):
        return self._size

    def clear(self):
        self.head = None
        self.tail = None
        self._size = 0

    def display(self):
        if self.is_empty():
            print("Doubly Linked List is empty")
            return
        current = self.head
        elements = []
        while current:
            elements.append(str(current.data))
            current = current.next
        print("Head <-> " + " <-> ".join(elements) + " <-> Tail")


# --- Simple Usage ---
dll = DoublyLinkedList()
dll.insert_end(10)
dll.insert_end(20)
dll.insert_front(5)
dll.display()                    # Head <-> 5 <-> 10 <-> 20 <-> Tail
dll.delete(10)
dll.display()                    # Head <-> 5 <-> 20 <-> Tail
