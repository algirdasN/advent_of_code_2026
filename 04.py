from functools import reduce
from operator import and_

LETTERS = "roygbv"
MAP = {x: 1 << i for i, x in enumerate(LETTERS)}
MAP["?"] = (1 << len(LETTERS)) - 1


def solve_pattern(pattern):
    l = len(pattern)
    for i in range(1, l):
        for j in range(i):
            if reduce(and_, pattern[j::i]) == 0:
                break
        else:
            return i

    return l


def main():
    with open("data/04.txt") as file:
        patterns = [[MAP[l] for l in p] for p in file.read().splitlines()]

    print(sum(solve_pattern(p) for p in patterns))

    mega_pattern = [i for p in patterns for i in p]
    print(solve_pattern(mega_pattern))


if __name__ == "__main__":
    main()
