class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    # Insert at beginning
    def insert_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    # Insert at end
    def insert_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head
        while temp.next is not None:
            temp = temp.next

        temp.next = new_node

    # Delete from beginning
    def delete_beginning(self):
        if self.head is None:
            print("List is empty")
            return

        self.head = self.head.next

    # Delete from end
    def delete_end(self):
        if self.head is None:
            print("List is empty")
            return

        if self.head.next is None:
            self.head = None
            return

        temp = self.head
        while temp.next.next is not None:
            temp = temp.next

        temp.next = None

    # Display
    def display(self):
        temp = self.head

        while temp is not None:
            print(temp.data, end=" -> ")
            temp = temp.next

        print("NULL")

    # Search
    def search(self, key):
        temp = self.head
        pos = 1

        while temp is not None:
            if temp.data == key:
                print("Found at position", pos)
                return

            temp = temp.next
            pos += 1

        print("Not found")

    # Insert at position
    def insert_position(self, data, pos):
        if pos < 1:
            print("Invalid position")
            return

        new_node = Node(data)

        if pos == 1:
            new_node.next = self.head
            self.head = new_node
            return

        temp = self.head

        for i in range(pos - 2):
            if temp is None:
                print("Invalid position")
                return
            temp = temp.next

        if temp is None:
            print("Invalid position")
            return

        new_node.next = temp.next
        temp.next = new_node

    # Reverse
    def reverse(self):
        prev = None
        current = self.head

        while current is not None:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node

        self.head = prev

    # delete_key
    def delete(self, key):
        if self.head is None:
            return None
        if self.head.data == key:
            removed = self.head.data
            self.head = self.head.next
            return removed
        current = self.head
        while current.next and current.next.data != key:
            current = current.next
        if current.next:
            removed = current.next.data
            current.next = current.next.next
            return removed
        return None


# Main program
ll = LinkedList()

ll.insert_end(10)
ll.insert_end(20)
ll.insert_end(30)

print("Original List:")
ll.display()

print("Insert at beginning:")
ll.insert_beginning(5)
ll.display()

print("Insert at position 3:")
ll.insert_position(15, 3)
ll.display()

print("Search 20:")
ll.search(20)

print("Delete by key:")
ll.delete(20)
ll.display()

print("Delete beginning:")
ll.delete_beginning()
ll.display()

print("Delete end:")
ll.delete_end()
ll.display()

print("Reverse List:")
ll.reverse()
ll.display()
