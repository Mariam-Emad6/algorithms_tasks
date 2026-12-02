import random
from collections import deque

# Island Counter: count groups of connected 1s in a grid (BFS flood fill)

SAMPLE = [
    "11000",
    "11000",
    "00100",
    "00011",
]


def count_islands(grid):
    rows = len(grid)
    cols = len(grid[0])
    seen = [[False] * cols for _ in range(rows)]
    labels = [[0] * cols for _ in range(rows)]
    count = 0
    sizes = []

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1 and not seen[r][c]:
                count += 1
                size = 0
                queue = deque([(r, c)])
                seen[r][c] = True
                while queue:
                    x, y = queue.popleft()
                    labels[x][y] = count
                    size += 1
                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        nx, ny = x + dx, y + dy
                        if 0 <= nx < rows and 0 <= ny < cols:
                            if grid[nx][ny] == 1 and not seen[nx][ny]:
                                seen[nx][ny] = True
                                queue.append((nx, ny))
                sizes.append(size)
    return count, sizes, labels


def parse(lines):
    return [[int(ch) for ch in line] for line in lines]


def show(grid, labels):
    for r in range(len(grid)):
        row = ""
        for c in range(len(grid[0])):
            row += str(labels[r][c]) if grid[r][c] == 1 else "."
        print(row)


def main():
    print("1 = sample grid, 2 = random grid")
    choice = input("Choose (Enter for 1): ").strip() or "1"
    if choice == "2":
        random.seed()
        grid = [[1 if random.random() < 0.4 else 0 for _ in range(10)] for _ in range(6)]
    else:
        grid = parse(SAMPLE)

    count, sizes, labels = count_islands(grid)
    print()
    print("Grid (each island has its own number):")
    show(grid, labels)
    print()
    print("Number of islands:", count)
    for i, s in enumerate(sizes, 1):
        print("  island", i, "size", s)
    if sizes:
        print("Biggest island:", max(sizes))


if __name__ == "__main__":
    main()