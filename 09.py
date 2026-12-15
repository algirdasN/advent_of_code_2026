import time

EMPTY = set()

BLOCKS = {
    "|": {(0, -1), (0, 1)},
    "-": {(-1, 0), (1, 0)},
    "F": {(-1, 0), (0, -1)},
    "7": {(-1, 0), (0, 1)},
    "L": {(0, -1), (1, 0)},
    "J": {(0, 1), (1, 0)},
    "#": {(0, 1), (1, 0), (0, -1), (-1, 0)},
}

LINKS = {
    "|": {(-1, 0), (1, 0)},
    "-": {(0, -1), (0, 1)},
    "F": {(0, 1), (1, 0)},
    "7": {(0, -1), (1, 0)},
    "L": {(-1, 0), (0, 1)},
    "J": {(-1, 0), (0, -1)},
}

COSTS = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}


def get_blocks(grid, x: int, y: int):
    blocks = set()
    if x == 0 or (1, 0) in BLOCKS.get(grid[x - 1][y], EMPTY):
        blocks.add((-1, 0))

    if x == len(grid) - 1 or (-1, 0) in BLOCKS.get(grid[x + 1][y], EMPTY):
        blocks.add((1, 0))

    if y == 0 or (0, 1) in BLOCKS.get(grid[x][y - 1], EMPTY):
        blocks.add((0, -1))

    if y == len(grid[0]) - 1 or (0, -1) in BLOCKS.get(grid[x][y + 1], EMPTY):
        blocks.add((0, 1))

    return blocks


def get_links(grid, x: int, y: int):
    links = set()
    if x > 0 and (1, 0) in LINKS.get(grid[x - 1][y], EMPTY):
        links.add((-1, 0))

    if x < len(grid) - 1 and (-1, 0) in LINKS.get(grid[x + 1][y], EMPTY):
        links.add((1, 0))

    if y > 0 and (0, 1) in LINKS.get(grid[x][y - 1], EMPTY):
        links.add((0, -1))

    if y < len(grid[0]) - 1 and (0, -1) in LINKS.get(grid[x][y + 1], EMPTY):
        links.add((0, 1))

    return links


def populate_grid(grid):
    i = 0
    j = 0
    while i < len(grid):
        while j < len(grid[0]):
            if grid[i][j] != ".":
                j += 1
                continue

            blocks = get_blocks(grid, i, j)
            links = get_links(grid, i, j)

            if len(blocks) != 2 and len(links) != 2:
                j += 1
                continue

            if len(blocks) == 2:
                grid[i][j] = next(k for k, v in BLOCKS.items() if v == blocks)
            elif len(links) == 2:
                grid[i][j] = next(k for k, v in LINKS.items() if v == links)

            if i > 0:
                i -= 1
                break

            if j > 0:
                j -= 1
        else:
            i += 1
            j = 0


def has_loop(grid, x, y):
    curr = (x, y)
    prev_dir = next(iter(LINKS[grid[x][y]]))
    while grid[curr[0]][curr[1]] != ".":
        next_dir = next(iter(LINKS[grid[curr[0]][curr[1]]] - {prev_dir}))
        prev_dir = (-next_dir[0], -next_dir[1])
        curr = (curr[0] + next_dir[0], curr[1] + next_dir[1])
        if curr == (x, y):
            return True

    return False


def get_allowed_traces(grid, x, y):
    blocks = get_blocks(grid, x, y)
    links = get_links(grid, x, y)

    return ({k for k, v in BLOCKS.items() if blocks <= v}
            & {k for k, v in LINKS.items() if links <= v})


def fill_grid(grid):
    empty_cells = [(i, j) for i, row in enumerate(grid) for j, cell in enumerate(row) if
        cell == "."]
    pointer = 0
    nxt = empty_cells[0]
    stck = [(nxt, get_allowed_traces(grid, *nxt))]

    while True:
        (x, y), allowed = stck[-1]
        if not allowed:
            stck.pop(-1)
            grid[x][y] = "."
            pointer -= 1
            continue

        trace = allowed.pop()
        grid[x][y] = trace
        if has_loop(grid, x, y):
            if pointer == len(empty_cells) - 1:
                break
            continue

        pointer += 1
        nxt = empty_cells[pointer]
        stck.append((nxt, get_allowed_traces(grid, *nxt)))


def calculate_cost(grid):
    total = 0
    for i, row in enumerate(grid):
        for j, cell in enumerate(row):
            total += (1 + i + 1000 * j) * COSTS.get(cell, 0)

    return total


def main():
    with open("data/09.txt") as file:
        grid = [[cell for cell in row] for row in file.read().splitlines()]

    start = time.perf_counter()
    populate_grid(grid)
    print(calculate_cost(grid))

    fill_grid(grid)
    print(calculate_cost(grid))
    print(time.perf_counter() - start)


if __name__ == "__main__":
    main()
