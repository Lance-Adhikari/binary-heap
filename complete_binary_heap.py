"""Array-based max-heap operations that preserve a complete tree."""

from complete_binary_tree_height import tree_height


def _check_index(heap, i):
    if not 0 <= i < len(heap):
        raise IndexError("Heap index is out of range.")


def sift_up(heap, i, trace=False):
    _check_index(heap, i)
    while i > 0:
        parent = (i - 1) // 2
        if heap[i] <= heap[parent]:
            break
        heap[i], heap[parent] = heap[parent], heap[i]
        i = parent
        if trace:
            print("SiftUp:", heap)


def sift_down(heap, i, trace=False):
    _check_index(heap, i)
    while True:
        largest = i
        left, right = 2 * i + 1, 2 * i + 2
        # Swap with the larger child so both child relationships can be repaired.
        if left < len(heap) and heap[left] > heap[largest]:
            largest = left
        if right < len(heap) and heap[right] > heap[largest]:
            largest = right
        if largest == i:
            break
        heap[i], heap[largest] = heap[largest], heap[i]
        i = largest
        if trace:
            print("SiftDown:", heap)


def insert(heap, value, trace=False):
    # Appending fills the next leftmost position without leaving a gap.
    heap.append(value)
    if trace:
        print("After append:", heap)
    sift_up(heap, len(heap) - 1, trace)


def get_max(heap):
    if not heap:
        raise IndexError("Heap is empty.")
    return heap[0]


def extract_max(heap, trace=False):
    maximum = get_max(heap)
    last = heap.pop()
    # Remove only the last position to preserve completeness.
    if heap:
        heap[0] = last
        if trace:
            print("After root replacement:", heap)
        sift_down(heap, 0, trace)
    return maximum


def change_priority(heap, i, value):
    _check_index(heap, i)
    previous = heap[i]
    heap[i] = value
    if value > previous:
        sift_up(heap, i)
    else:
        sift_down(heap, i)


def remove(heap, i):
    _check_index(heap, i)
    removed = heap[i]
    last = heap.pop()
    if i < len(heap):
        heap[i] = last
        # The replacement may need to move toward either the root or a leaf.
        if i > 0 and heap[i] > heap[(i - 1) // 2]:
            sift_up(heap, i)
        else:
            sift_down(heap, i)
    return removed


def is_max_heap(heap):
    return all(heap[(i - 1) // 2] >= heap[i] for i in range(1, len(heap)))


def main():
    heap = [42, 29, 18, 7, 14, 11, 12, 4, 6]
    print("Original heap:", heap)
    print("Original height:", tree_height(len(heap)))
    insert(heap, 30, trace=True)
    print("After insertion:", heap)
    print("Height:", tree_height(len(heap)))
    print("Extracted maximum:", extract_max(heap, trace=True))
    print("Final heap:", heap)
    print("Final height:", tree_height(len(heap)))


if __name__ == "__main__":
    main()
