# Create a Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Create a LinkedList class
class LinkedList:
    def __init__(self):
        self.head = None

    # Insert a node at the end
    def insert(self, data):
        new = Node(data)

        if self.head is None:
            self.head = new
        else:
            temp = self.head

            while temp.next:
                temp = temp.next

            temp.next = new

    # Delete a node by its value
    def delete(self, data):
        temp = self.head

        if temp is None:
            print("List is empty")
            return

        if temp.data == data:
            self.head = temp.next
            return

        while temp.next:
            if temp.next.data == data:
                temp.next = temp.next.next
                return

            temp = temp.next

        print("Node not found")

    # Display all nodes
    def display(self):
        temp = self.head

        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next

        print("None")


# Create linked list object
l = LinkedList()

# Insert elements
l.insert(10)
l.insert(20)
l.insert(30)

# Display linked list
print("Linked List:")
l.display()

# Delete node with value 20
l.delete(20)

# Display linked list after deletion
print("After Deletion:")
l.display()