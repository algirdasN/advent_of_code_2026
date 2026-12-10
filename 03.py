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
    max_x = len(grid)
    max_y = len(grid[0])
    max_square = min(max_x, max_y)

    matches = 0
    for offset in range(1, max_square):
        for row in range(max_x - offset):
            for column in range(max_y - offset):
                for i in range(offset):
                    matches += "#" == grid[row][column + i] \
                               == grid[row + i][column + offset] \
                               == grid[row + offset][column + offset - i] \
                               == grid[row + offset - i][column]

    print(matches)


def main():
    with open("data/03.txt") as file:
        grid = file.read().splitlines()

    solve_simple(grid)
    solve_rotation(grid)


if __name__ == "__main__":
    main()
