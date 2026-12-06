class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class Deque:
    def __init__(self):
        self.front = None
        self.rear = None
        self._size = 0

    def is_empty(self):
        return self.front is None

    def add_front(self, data):
        new_node = Node(data)
        if self.is_empty():
            self.front = self.rear = new_node
        else:
            new_node.next = self.front
            self.front.prev = new_node
            self.front = new_node
        self._size += 1

    def add_rear(self, data):
        new_node = Node(data)
        if self.is_empty():
            self.front = self.rear = new_node
        else:
            new_node.prev = self.rear
            self.rear.next = new_node
            self.rear = new_node
        self._size += 1

    def remove_front(self):
        if self.is_empty():
            return None
        removed = self.front.data
        if self.front == self.rear:
            self.front = self.rear = None
        else:
            self.front = self.front.next
            self.front.prev = None
        self._size -= 1
        return removed

    def remove_rear(self):
        if self.is_empty():
            return None
        removed = self.rear.data
        if self.front == self.rear:
            self.front = self.rear = None
        else:
            self.rear = self.rear.prev
            self.rear.next = None
        self._size -= 1
        return removed

    def peek_front(self):
        return None if self.is_empty() else self.front.data

    def peek_rear(self):
        return None if self.is_empty() else self.rear.data

    def size(self):
        return self._size

    def clear(self):
        self.front = None
        self.rear = None
        self._size = 0

    def display(self):
        if self.is_empty():
            print("Deque is empty")
            return
        current = self.front
        elements = []
        while current:
            elements.append(str(current.data))
            current = current.next
        print("Front <-> " + " <-> ".join(elements) + " <-> Rear")


# --- Simple Usage ---
dq = Deque()
dq.add_rear(10)
dq.add_rear(20)
dq.add_front(5)
dq.display()                            # Front <-> 5 <-> 10 <-> 20 <-> Rear
print("Removed Rear:", dq.remove_rear()) # Removed Rear: 20
dq.display()                            # Front <-> 5 <-> 10 <-> Rear
