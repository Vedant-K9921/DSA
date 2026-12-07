class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class CircularQueue:
    def __init__(self):
        self.front = None
        self.rear = None
        self._size = 0

    def is_empty(self):
        return self.front is None

    def enqueue(self, data):
        new_node = Node(data)
        if self.is_empty():
            self.front = self.rear = new_node
            self.rear.next = self.front
        else:
            self.rear.next = new_node
            self.rear = new_node
            self.rear.next = self.front
        self._size += 1

    def dequeue(self):
        if self.is_empty():
            return None
        removed = self.front.data
        if self.front == self.rear:
            self.front = self.rear = None
        else:
            self.front = self.front.next
            self.rear.next = self.front
        self._size -= 1
        return removed

    def peek(self):
        if self.is_empty():
            return None
        return self.front.data

    def size(self):
        return self._size

    def clear(self):
        self.front = None
        self.rear = None
        self._size = 0

    def display(self):
        if self.is_empty():
            print("Circular Queue is empty")
            return
        current = self.front
        elements = []
        while True:
            elements.append(str(current.data))
            current = current.next
            if current == self.front:
                break
        print("Front -> " + " -> ".join(elements) + " -> (Back to Front)")


# --- Simple Usage ---
cq = CircularQueue()
cq.enqueue(10)
cq.enqueue(20)
cq.enqueue(30)
cq.display()                     # Front -> 10 -> 20 -> 30 -> (Back to Front)
print("Dequeued:", cq.dequeue()) # Dequeued: 10
cq.display()                     # Front -> 20 -> 30 -> (Back to Front)
