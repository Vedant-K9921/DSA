class Node:
    def __init__(self, data, priority):
        self.data = data
        self.priority = priority
        self.next = None


class PriorityQueue:
    def __init__(self):
        self.front = None
        self._size = 0

    def is_empty(self):
        return self.front is None

    def enqueue(self, data, priority):
        new_node = Node(data, priority)
        if self.is_empty() or priority < self.front.priority:
            new_node.next = self.front
            self.front = new_node
        else:
            current = self.front
            while current.next and current.next.priority <= priority:
                current = current.next
            new_node.next = current.next
            current.next = new_node
        self._size += 1

    def dequeue(self):
        if self.is_empty():
            return None
        removed = self.front.data
        self.front = self.front.next
        self._size -= 1
        return removed

    def peek(self):
        return None if self.is_empty() else self.front.data

    def size(self):
        return self._size

    def clear(self):
        self.front = None
        self._size = 0

    def display(self):
        if self.is_empty():
            print("Priority Queue is empty")
            return
        current = self.front
        elements = []
        while current:
            elements.append(f"{current.data}(p:{current.priority})")
            current = current.next
        print("Front -> " + " -> ".join(elements))


# --- Simple Usage ---
pq = PriorityQueue()
pq.enqueue("Low task", 3)
pq.enqueue("Urgent task", 1)
pq.enqueue("Medium task", 2)
pq.display()                       # Front -> Urgent task(p:1) -> Medium task(p:2) -> Low task(p:3)
print("Dequeued:", pq.dequeue())   # Dequeued: Urgent task
pq.display()                       # Front -> Medium task(p:2) -> Low task(p:3)
