"""Calculate complete-tree height by repeatedly halving the node count."""


def tree_height(n, trace=False):
    if isinstance(n, bool) or not isinstance(n, int) or n < 0:
        raise ValueError("Node count must be a nonnegative integer.")
    # Height counts edges; an empty tree uses height -1.
    if n == 0:
        return -1
    height = 0
    while n > 1:
        n = n // 2
        height = height + 1
        if trace:
            print("Remaining:", n)
            print("Height:", height)
    return height


def main():
    print("Final height:", tree_height(10, trace=True))
    for n in [15, 100, 1000, 1000000, 1073741824]:
        print("Nodes:", n, "Height:", tree_height(n))


if __name__ == "__main__":
    main()
