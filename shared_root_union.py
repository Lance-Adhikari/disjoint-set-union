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
    # First set
    node3 = Node(3)
    node4 = Node(4)
    node7 = Node(7)

    node3.next = node4
    node4.next = node7

    # Second set
    node9 = Node(9)
    node2 = Node(2)
    node8 = Node(8)

    node9.next = node2
    node2.next = node8

    print("Before merging:")
    print("Find(3):", find(node3))
    print("Find(9):", find(node9))

    # Both chains will end at node7, creating a shared representative.
    node8.next = node7

    print("After merging:")
    print("Find(3):", find(node3))
    print("Find(9):", find(node9))
    print("Find(8):", find(node8))


if __name__ == "__main__":
    main()
