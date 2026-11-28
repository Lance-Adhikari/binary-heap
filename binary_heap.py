class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


def main():
    # Create the root
    root = Node(25)

    # Create the second level
    root.left = Node(18)
    root.right = Node(20)

    # Create the third level
    root.left.left = Node(5)
    root.left.right = Node(12)

    root.right.left = Node(8)
    root.right.right = Node(15)

    # In a max-heap, the root holds the maximum value.
    maximum = root.key

    print("Maximum:", maximum)


if __name__ == "__main__":
    main()
