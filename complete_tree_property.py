"""Check completeness separately from max-heap ordering."""

from collections import deque
from heap_property import Node, check_heap


def is_complete(root):
    queue = deque([root])
    gap_seen = False
    while queue:
        node = queue.popleft()
        if node is None:
            gap_seen = True
        else:
            # Level-order traversal must never find a node after an empty slot.
            if gap_seen:
                return False
            queue.append(node.left)
            queue.append(node.right)
    return True


def main():
    root = Node(42)
    root.left, root.right = Node(29), Node(18)
    root.left.left = Node(7)
    print("Complete:", is_complete(root))
    print("Max heap:", is_complete(root) and check_heap(root))
    root.right.right = Node(12)
    print("Complete after adding a node beyond a gap:", is_complete(root))


if __name__ == "__main__":
    main()
