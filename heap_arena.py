"""Console tree builder, array navigator, and score leaderboard."""

from complete_binary_heap import insert, extract_max
from complete_binary_tree_height import tree_height
from heap_array_navigation import relatives


def show_tree(values):
    start, width = 0, 1
    while start < len(values):
        print("Level:", values[start:start + width])
        start = start + width
        width = width * 2
    print("Array:", values)
    print("Nodes:", len(values), "Height:", tree_height(len(values)))


def main():
    scores = [42, 29, 18, 7, 14, 11, 12]
    print("Commands: insert SCORE, extract, reset, build N, node INDEX BASE, quit")
    show_tree(scores)
    while True:
        try:
            parts = input("> ").split()
        except EOFError:
            break
        if not parts:
            continue
        try:
            if parts == ["quit"]:
                break
            if parts[0] == "insert" and len(parts) == 2:
                score = int(parts[1])
                if not 0 <= score <= 999 or len(scores) >= 15:
                    raise ValueError("Use scores 0 to 999 and at most 15 active entries.")
                insert(scores, score, trace=True)
            elif parts == ["extract"]:
                print("Highest score:", extract_max(scores, trace=True))
            elif parts == ["reset"]:
                scores = [42, 29, 18, 7, 14, 11, 12]
            elif parts[0] == "build" and len(parts) == 2:
                n = int(parts[1])
                if not 0 <= n <= 15:
                    raise ValueError("Use 0 to 15 nodes.")
                # These numbers label positions, not heap priorities.
                show_tree(list(range(1, n + 1)))
                continue
            elif parts[0] == "node" and len(parts) == 3:
                i, base = int(parts[1]), int(parts[2])
                for name, index in relatives(scores, i, base).items():
                    value = scores[index - base] if index is not None else None
                    print(name, "index:", index, "value:", value)
                continue
            else:
                raise ValueError("Unknown command or incorrect arguments.")
            show_tree(scores)
        except (ValueError, IndexError) as error:
            print(error)


if __name__ == "__main__":
    main()
