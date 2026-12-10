def main():
    with open("data/03.txt") as file:
        grid = file.read().splitlines()

    row_masks = []
    for row in grid:
        mask = 0
        for cell in row:
            mask <<= 1
            mask += cell == "#"
        row_masks.append(mask)

    max_x = len(grid[0])
    max_y = len(grid)
    max_square = min(max_x, max_y)

    matches = 0
    for offset in range(1, max_square):
        for row in range(max_y - offset):
            common_mask = row_masks[row] & row_masks[row + offset]
            matches += (common_mask & (common_mask >> offset)).bit_count()

    print(matches)


if __name__ == "__main__":
    main()
