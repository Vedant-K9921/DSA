class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Queue:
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
        else:
            self.rear.next = new_node
            self.rear = new_node
        self._size += 1

    def dequeue(self):
        if self.is_empty():
            return None
        removed = self.front.data
        self.front = self.front.next
        if self.front is None:
            self.rear = None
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
            print("Queue is empty")
            return
        current = self.front
        elements = []
        while current:
            elements.append(str(current.data))
            current = current.next
        print("Front -> " + " -> ".join(elements) + " <- Rear")


# --- Simple Usage ---
q = Queue()

q.enqueue(10)
q.enqueue(20)
q.enqueue(30)

q.display()                    # Front -> 10 -> 20 -> 30 <- Rear
print("Size:", q.size())       # Size: 3
print("Front:", q.peek())      # Front: 10
print("Dequeued:", q.dequeue()) # Dequeued: 10
q.display()                    # Front -> 20 -> 30 <- Rear

q.clear()
q.display()                    # Queue is empty
