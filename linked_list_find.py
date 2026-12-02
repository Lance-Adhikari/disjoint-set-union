class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


def find(node):
    current = node

    # Follow links to the terminal node, which represents the set.
    while current.next is not None:
        current = current.next

    return current.value


def main():
    # Create nodes
    a = Node(3)
    b = Node(4)
    c = Node(7)

    # Connect nodes: 3 -> 4 -> 7
    a.next = b
    b.next = c

    print("Find(3):", find(a))
    print("Find(4):", find(b))
    print("Find(7):", find(c))


if __name__ == "__main__":
    main()
