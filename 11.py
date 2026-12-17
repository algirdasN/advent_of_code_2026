def main():
    with open("data/11.txt") as file:
        instructions = [line.split(" if ") for line in file.read().splitlines()]

    env = {"acc": 2026}
    for i in instructions:
        if len(i) == 1 or eval(i[1], env):
            exec(i[0], env)

    print(env["acc"])


if __name__ == "__main__":
    main()
