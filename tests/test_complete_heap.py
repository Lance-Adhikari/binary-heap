import random
import unittest
from complete_binary_heap import insert, extract_max, change_priority, remove, is_max_heap
from complete_binary_tree_height import tree_height
from heap_array_navigation import relatives
from complete_tree_property import is_complete
from heap_property import Node


class HeapTests(unittest.TestCase):
    def test_example(self):
        heap = [42, 29, 18, 7, 14, 11, 12, 4, 6]
        insert(heap, 30)
        self.assertEqual(heap, [42, 30, 18, 7, 29, 11, 12, 4, 6, 14])
        self.assertEqual(extract_max(heap), 42)
        self.assertEqual(heap, [30, 29, 18, 7, 14, 11, 12, 4, 6])

    def test_height(self):
        for n, expected in [(0, -1), (1, 0), (10, 3), (15, 3), (100, 6),
                            (1000, 9), (1000000, 19), (1073741824, 30)]:
            self.assertEqual(tree_height(n), expected)
        for n in [-1, 1.5, True]:
            with self.assertRaises(ValueError):
                tree_height(n)

    def test_navigation(self):
        heap = [42, 29, 18, 7, 14, 11, 12]
        self.assertEqual(relatives(heap, 1), dict(parent=0, left=3, right=4))
        self.assertEqual(relatives(heap, 2, 1), dict(parent=1, left=4, right=5))
        self.assertIsNone(relatives(heap, 0)["parent"])
        self.assertIsNone(relatives(heap, 6)["left"])
        for i in [-1, 7]:
            with self.assertRaises(IndexError):
                relatives(heap, i)

    def test_completeness(self):
        self.assertTrue(is_complete(None))
        root = Node(10)
        root.left = Node(5)
        self.assertTrue(is_complete(root))
        root.right = Node(8)
        root.right.left = Node(7)
        self.assertFalse(is_complete(root))
        root.left.left, root.left.right = Node(4), Node(3)
        self.assertTrue(is_complete(root))
        root.left = None
        self.assertFalse(is_complete(root))

    def test_random_operations_against_multiset(self):
        rng = random.Random(42)
        heap, expected = [], []
        for _ in range(500):
            action = rng.choice(["insert", "extract", "change", "remove"])
            if not heap or action == "insert":
                value = rng.randrange(-20, 21)
                insert(heap, value)
                expected.append(value)
            elif action == "extract":
                value = max(expected)
                self.assertEqual(extract_max(heap), value)
                expected.remove(value)
            else:
                i = rng.randrange(len(heap))
                old = heap[i]
                expected.remove(old)
                if action == "change":
                    value = rng.randrange(-20, 21)
                    change_priority(heap, i, value)
                    expected.append(value)
                else:
                    self.assertEqual(remove(heap, i), old)
            self.assertTrue(is_max_heap(heap))
            self.assertEqual(sorted(heap), sorted(expected))
        self.assertEqual([extract_max(heap) for _ in range(len(heap))], sorted(expected, reverse=True))

    def test_empty_singleton_and_invalid_index(self):
        with self.assertRaises(IndexError):
            extract_max([])
        heap = []
        insert(heap, 5)
        self.assertEqual(extract_max(heap), 5)
        self.assertEqual(heap, [])
        with self.assertRaises(IndexError):
            remove([1], -1)
        with self.assertRaises(IndexError):
            change_priority([1], 1, 2)


if __name__ == "__main__":
    unittest.main()
