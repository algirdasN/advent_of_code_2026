def solve_simple(grid):
    row_masks = []
    for row in grid:
        mask = 0
        for cell in row:
            mask <<= 1
            mask += cell == "#"
        row_masks.append(mask)

    max_x = len(grid)
    max_y = len(grid[0])
    max_square = min(max_x, max_y)

    matches = 0
    for offset in range(1, max_square):
        for row in range(max_x - offset):
            common_mask = row_masks[row] & row_masks[row + offset]
            matches += (common_mask & (common_mask >> offset)).bit_count()

    print(matches)


def solve_rotation(grid):
    tree_list = []
    tree_set = set()
    for i, row in enumerate(grid):
        for j, cell in enumerate(row):
            if cell == "#":
                tree_list.append((i, j))
                tree_set.add((i, j))

    matches = 0
    for i, tree in enumerate(tree_list):
        for other in tree_list[i:]:
            vec = (other[0] - tree[0], other[1] - tree[1])
            if vec[0] < 0 or vec[1] <= 0:
                continue

            if (tree[0] + vec[1], tree[1] - vec[0]) in tree_set and \
                    (tree[0] + vec[0] + vec[1], tree[1] - vec[0] + vec[1]) in tree_set:
                matches += 1

    print(matches)


def main():
    with open("data/03.txt") as file:
        grid = file.read().splitlines()

    solve_simple(grid)
    solve_rotation(grid)


if __name__ == "__main__":
    main()
