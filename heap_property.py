class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


def check_heap(node):
    """Check max-heap ordering, without checking tree completeness."""
    # An empty subtree has no ordering violations.
    if node is None:
        return True

    # A parent must be at least as large as its left child.
    if node.left is not None:
        if node.left.key > node.key:
            return False

    # Apply the same rule to the right child.
    if node.right is not None:
        if node.right.key > node.key:
            return False

    # Every subtree must also satisfy max-heap ordering.
    return check_heap(node.left) and check_heap(node.right)


def main():
    # Build the binary tree
    root = Node(25)

    root.left = Node(18)
    root.right = Node(20)

    root.left.left = Node(5)
    root.left.right = Node(12)

    root.right.left = Node(8)
    root.right.right = Node(15)

    # Check the heap property
    print(check_heap(root))


if __name__ == "__main__":
    main()
