from collections import deque

PATH = "."
CRYSTAL = "#"
ROBOT = "@"
SHELTER = "S"


def get_neighbors(x, y):
    return {(x, y + 1), (x + 1, y), (x, y - 1), (x - 1, y)}


def walk_robot(region, robot):
    distances = {robot: 0}
    queue = deque([robot])

    while queue:
        node = queue.popleft()
        if region[node[0]][node[1]] == SHELTER:
            return distances[node]

        neighbors = [pos for pos in get_neighbors(node[0], node[1]) if
            pos not in distances and region[pos[0]][pos[1]] != CRYSTAL]

        for neighbor in neighbors:
            distances[neighbor] = distances[node] + 1
            queue.append(neighbor)

    raise RuntimeError("No valid path")


def main():
    with open("data/10.txt") as file:
        regions = [region.splitlines() for region in file.read().split("\n\n")]

    total = 1
    for region in regions:
        robots = [(i, j) for i, row in enumerate(region) for j, cell in enumerate(row)
            if cell == ROBOT]
        total *= sum(walk_robot(region, robot) for robot in robots)

    print(total)


if __name__ == "__main__":
    main()
