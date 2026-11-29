"""Find relatives using either zero-based or one-based positions."""


def relatives(heap, i, base=0):
    if base not in (0, 1):
        raise ValueError("Index base must be 0 or 1.")
    if not base <= i < len(heap) + base:
        raise IndexError("Node index is outside the tree.")
    if base == 0:
        parent, left, right = (i - 1) // 2, 2 * i + 1, 2 * i + 2
    else:
        parent, left, right = i // 2, 2 * i, 2 * i + 1
    # The root has no parent; leaves may have no children.
    return {
        "parent": parent if i > base else None,
        "left": left if left < len(heap) + base else None,
        "right": right if right < len(heap) + base else None,
    }


def main():
    heap = [42, 29, 18, 7, 14, 11, 12]
    i = 1
    print("Current node:", heap[i])
    for relationship, index in relatives(heap, i).items():
        print(relationship.capitalize() + ":", heap[index] if index is not None else None)


if __name__ == "__main__":
    main()
