def main():
    with open("data/03.txt") as file:
        grid = file.read().splitlines()

    grid_mask = 0
    for row in grid:
        for cell in row:
            grid_mask <<= 1
            grid_mask += cell == "#"

    max_x = len(grid[0])
    max_y = len(grid)
    max_square = min(max_x, max_y)

    matches = 0
    for size_offset in range(1, max_square):
        square_mask = 1
        square_mask <<= size_offset
        square_mask += 1
        square_mask <<= size_offset * (max_x - 1)
        square_mask += 1
        square_mask <<= size_offset
        square_mask += 1

        for _ in range(max_y - size_offset):
            temp_mask = square_mask
            for _ in range(max_x - size_offset):
                matches += (grid_mask & temp_mask) == temp_mask
                temp_mask <<= 1
            square_mask <<= max_y

    print(matches)


if __name__ == "__main__":
    main()
