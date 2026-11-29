# Complete Binary Trees

## Shape and ordering

A complete binary tree fills every level except possibly the last, which fills from left to right without gaps. A right child without a left child is not complete. A perfect tree fills every level: every perfect tree is complete, but a complete tree need not be perfect.

A max-heap also requires each parent to be at least as large as its children. Completeness controls shape; heap ordering controls values. The original `check_heap` checks ordering only. `is_complete` checks shape using level-order traversal: no occupied slot may follow an empty one.

## Height

Height counts edges, so a single node has height 0. The examples use -1 for an empty tree. A nonempty tree has height + 1 levels.

At level k there are at most 2^k nodes. A perfect tree with L levels has:

```text
n = 1 + 2 + 4 + ... + 2^(L - 1) = 2^L - 1
L = log2(n + 1)
```

For a complete tree, `2^h <= n < 2^(h + 1)`, so `h = floor(log2(n))`. Repeated integer division by 2 computes this without floating point rounding.

| Nodes | Complete-tree height |
|---:|---:|
| 10 | 3 |
| 15 | 3 |
| 100 | 6 |
| 1,000 | 9 |
| 1,000,000 | 19 |
| 1,073,741,824 | 30 |

With 15 nodes, a chain has height 14 but a complete tree has height 3. Filling the five remaining slots of a 10-node complete tree does not increase its height.

## Arrays and navigation

Store values level by level, left to right: `[42, 29, 18, 7, 14, 11, 12]`. Positions determine relationships, so separate node objects and child pointers are unnecessary.

| Relationship | Zero-based | One-based |
|---|---|---|
| Root | 0 | 1 |
| Parent | (i - 1) // 2 | i // 2 |
| Left child | 2 * i + 1 | 2 * i |
| Right child | 2 * i + 2 | 2 * i + 1 |

The root has no parent. Child positions must fall within the stored array. Switching numbering systems changes indices, not the tree. At zero-based index 1, value 29 has parent 42 and children 7 and 14.

## Preserving completeness

Insertion appends to the next available position, then sifts upward. Extraction replaces the root with the last value, removes the last position, then sifts downward. Sifting swaps values along one path without changing shape. Always choose the larger child when sifting down in a max-heap.

The supplied insertion example starts with `[42, 29, 18, 7, 14, 11, 12, 4, 6]`. Inserting 30 swaps it with 14, then 29:

```text
[42, 30, 18, 7, 29, 11, 12, 4, 6, 14]
```

Extracting 42 moves 14 to the root, then swaps it with 30 and 29:

```text
[30, 29, 18, 7, 14, 11, 12, 4, 6]
```

Both results have height 3. Priority changes sift up for an increase and down for a decrease. Removing a known index replaces it with the last value and repairs ordering in the required direction.

## Complexity

| Operation | Cost |
|---|---|
| Get maximum | O(1) |
| Calculate parent or child index | O(1) |
| Sift up or down | O(h) = O(log n) |
| Insert | O(log n) amortized with a dynamic array |
| Extract maximum | O(log n) heap work |
| Change priority or remove at a known index | O(log n) heap work |
| Check ordering or completeness | O(n) |

Finding a value's index takes O(n) without an additional lookup structure. List resizing can make an individual mutation O(n), while end-of-list growth and shrinkage have amortized constant cost. Diagnostic printing is excluded from these bounds. Sifting follows one path; an arbitrary tall binary tree would only guarantee O(n).

## Console practice

Run `python heap_arena.py`. It supports up to 15 scores between 0 and 999.

```text
build 10
node 1 0
node 2 1
insert 50
insert 100
insert 1
extract
extract
extract
reset
quit
```

`build N` displays positions level by level without changing the score heap. Try counts 1 through 15, then reduce the count to model removing the last node. `node INDEX BASE` inspects the score heap using base 0 or 1.

Starting from the initial seven scores, inserting 50 takes 3 swaps and makes it the root. Inserting 100 next also takes 3 swaps. Inserting 1 takes no swaps. The next three extracted scores are 100, 50, and 42. Fill the heap to 15 entries, then extract everything: the scores leave in descending order. This illustrates the idea behind heap sort.

## Review

1. Can the last level be partially filled? Yes, if occupied positions are leftmost.
2. What is the height of a 15-node complete tree? 3 edges, or 4 levels.
3. What is the zero-based parent of index 6? Index 2.
4. Where does insertion place a new node? At the next level-order position, the array end.
5. Which leaf replaces an extracted root? The rightmost occupied leaf on the last level.
6. Does max-heap ordering alone guarantee completeness? No; shape and ordering are separate requirements.
