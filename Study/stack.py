class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Stack:
    def __init__(self):
        self.top = None
        self._size = 0

    def is_empty(self):
        return self.top is None

    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node
        self._size += 1

    def pop(self):
        if self.is_empty():
            return None
        popped = self.top.data
        self.top = self.top.next
        self._size -= 1
        return popped

    def peek(self):
        if self.is_empty():
            return None
        return self.top.data

    def size(self):
        return self._size

    def clear(self):
        self.top = None
        self._size = 0

    def display(self):
        if self.is_empty():
            print("Stack is empty")
            return
        current = self.top
        elements = []
        while current:
            elements.append(str(current.data))
            current = current.next
        print("Top -> " + " -> ".join(elements))


# --- Simple Usage ---
s = Stack()

s.push(10)
s.push(20)
s.push(30)

s.display()                  # Top -> 30 -> 20 -> 10
print("Size:", s.size())     # Size: 3
print("Top:", s.peek())      # Top: 30
print("Popped:", s.pop())    # Popped: 30
s.display()                  # Top -> 20 -> 10

s.clear()
s.display()                  # Stack is empty
