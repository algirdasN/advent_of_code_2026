SEQUENCE = "roygbv"
LENGTH = len(SEQUENCE)
MAP = {x: i or LENGTH for i, x in enumerate(SEQUENCE)}


def run_program(program):
    curr = "r"
    distance = 0

    for nxt in program:
        distance += (MAP[nxt] - MAP[curr]) % LENGTH or LENGTH
        curr = nxt

    return distance


def main():
    with open("data/02.txt") as file:
        program = file.readline()

    print(run_program(program))

    max_program = sorted([x for x in program], key=lambda x: MAP[x], reverse=True)

    print(run_program(max_program))


if __name__ == "__main__":
    main()
