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
        square_mask = 1
        square_mask <<= offset
        square_mask += 1

        for row in range(max_y - offset):
            temp_mask = square_mask
            common_mask = row_masks[row] & row_masks[row + offset]
            for _ in range(max_x - offset):
                matches += (common_mask & temp_mask) == temp_mask
                temp_mask <<= 1

    print(matches)


if __name__ == "__main__":
    main()
