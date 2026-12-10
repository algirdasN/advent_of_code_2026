SEQUENCE = "roygbv"
MAP = {x: i for i, x in enumerate(SEQUENCE)}
LENGTH = len(SEQUENCE)


def main():
    with open("data/02.txt") as file:
        program = file.readline()

    curr = "r"
    distance = 0

    for nxt in program:
        distance += (MAP[nxt] - MAP[curr]) % LENGTH or LENGTH
        curr = nxt

    print(distance)


if __name__ == "__main__":
    main()
