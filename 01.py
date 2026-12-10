import math
from collections import Counter


def main():
    with open("data/01.txt") as file:
        numbers = [int(line) for line in file.read().splitlines()]

    counts = Counter(numbers).most_common()

    print(math.prod(pair[0] for pair in counts[:3]))
    print(math.prod(pair[0] for pair in counts[-3:]))


if __name__ == "__main__":
    main()
