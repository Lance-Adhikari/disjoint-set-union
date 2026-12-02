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
    # First linked list: 3 -> 4 -> 7
    node3 = Node(3)
    node4 = Node(4)
    node7 = Node(7)

    node3.next = node4
    node4.next = node7

    # Second linked list: 9 -> 2 -> 8
    node9 = Node(9)
    node2 = Node(2)
    node8 = Node(8)

    node9.next = node2
    node2.next = node8

    print("Before Union:")
    print("Find(3):", find(node3))
    print("Find(9):", find(node9))

    # Attach the first tail to the second head; the new representative is node8.
    node7.next = node9

    print("After Union:")
    print("Find(3):", find(node3))
    print("Find(9):", find(node9))

    print("Connected:", find(node3) == find(node9))


if __name__ == "__main__":
    main()
