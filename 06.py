from collections import defaultdict

L1 = "1"
L2 = "2"
L3 = "3"
L_TARGET = "2026"

ANCHORS = {L1: (47, 30), L2: (29, 59), L3: (56, 35)}


def build_graph(lights):
    graph = defaultdict(set)
    for light in lights:
        this, links = light.split("-")
        other = links.split(",")
        graph[this] |= set(other)
        for l in other:
            graph[l].add(this)

    return graph


def add_diagonal(graph, offsets, links):
    next_links = set()
    for link in links:
        next_links.update(x for x in graph[link] if x not in offsets)
        added = [x for x in graph[link] if x in offsets]
        if len(added) == 1:
            added_offset = offsets[added[0]]
            offsets[link] = (
                added_offset[0] + 1 if added_offset[0] else 0,
                added_offset[1] + 1 if added_offset[1] else 0,
            )
            continue

        added_offsets = [offsets[x] for x in added]
        offsets[link] = (
            max(added_offsets[0][0], added_offsets[1][0]),
            max(added_offsets[0][1], added_offsets[1][1]),
        )

    return next_links


def build_offsets(graph):
    corner, links = next((k, v) for k, v in graph.items() if len(v) == 2)
    next_links = {nxt for link in links for nxt in graph[link] if nxt != corner}
    offsets = {corner: (0, 0), links.pop(): (0, 1), links.pop(): (1, 0)}

    while next_links:
        next_links = add_diagonal(graph, offsets, next_links)

    return offsets


def check_offsets(offsets):
    calc_pair = lambda c, o: (c[0] - o[0], c[1] - o[1])
    zeroes = [calc_pair(coord, offsets[light]) for light, coord in ANCHORS.items()]
    return all(z == zeroes[0] for z in zeroes[1:])


def flip_offsets(offsets):
    return {k: (v[1], v[0]) for k, v in offsets.items()}


def rotate_offsets(offsets: dict[str, tuple[int, int]]):
    max_x: int = max(x[0] for x in offsets.values())
    return {k: (v[1], max_x - v[0]) for k, v in offsets.items()}


def align_offsets(offsets):
    for _ in range(4):
        if check_offsets(offsets):
            return offsets
        offsets = rotate_offsets(offsets)

    offsets = flip_offsets(offsets)

    for _ in range(4):
        if check_offsets(offsets):
            return offsets
        offsets = rotate_offsets(offsets)

    raise RuntimeError("Not possible")


def main():
    with open("data/06.txt") as file:
        lights = file.read().splitlines()

    graph = build_graph(lights)
    offsets = build_offsets(graph)
    max_x = max(x[0] for x in offsets.values())
    max_y = max(x[1] for x in offsets.values())
    print(next(k for k, v in offsets.items() if v == (max_x // 2, max_y // 2)))

    offsets = align_offsets(offsets)
    zero = (ANCHORS[L1][0] - offsets[L1][0], ANCHORS[L1][1] - offsets[L1][1])
    print((zero[0] + offsets[L_TARGET][0], zero[1] + offsets[L_TARGET][1]))


if __name__ == "__main__":
    main()
