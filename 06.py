from collections import defaultdict


def build_graph(lights):
    graph = defaultdict(set)
    for light in lights:
        this, links = light.split("-")
        other = links.split(",")
        graph[this] |= set(other)
        for l in other:
            graph[l].add(this)

    return graph


def main():
    with open("data/06.txt") as file:
        lights = file.read().splitlines()

    graph = build_graph(lights)

    while len(graph) > 1:
        edges = [x for x in graph if 0 < len(graph[x]) < 4]
        for edge in edges:
            links = graph[edge]
            for link in links:
                if link not in edges:
                    graph[link].remove(edge)
            graph.pop(edge)

    print(graph.popitem()[0])


if __name__ == "__main__":
    main()
