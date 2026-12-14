import math


def solve_password(seed, start, length):
    seed_length = len(seed)
    letter_positions = list(range(start, start + length))

    while any(l > seed_length for l in letter_positions):
        new_positions = []
        for p in letter_positions:
            if p < seed_length:
                new_positions.append(p)
                continue

            step = math.ceil((math.sqrt(1 + 8 * (p - seed_length)) - 1) / 2)
            back_pos_in_step = int(step * (step + 1) / 2) - (p - seed_length)
            new_positions.append(step + back_pos_in_step)

        letter_positions = new_positions

    return "".join(seed[p - 1] for p in letter_positions)


def main():
    with open("data/08.txt") as file:
        data = file.read().splitlines()

    seed = data[0].split(": ")[1]
    start = int(data[1].split(": ")[1])
    length = int(data[2].split(": ")[1])

    print(solve_password(seed, start, length))
    print(solve_password(seed, 100000000000000 + start, length))


if __name__ == "__main__":
    main()
