import functools
import re

DIGIT_PATTERN = re.compile(r"\[(\d)]")
MULT_PATTERN = re.compile(r"\[\*(\d)]")
DIV_PATTERN = re.compile(r"\[/(\d)]")
REPLACE_PATTERN = re.compile(r"\[(\d)->(\d)]")


@functools.lru_cache(maxsize=None)
def resolve_command(value, command):
    if m := DIGIT_PATTERN.match(command):
        result = value * 10 + int(m.group(1))

    elif m := MULT_PATTERN.match(command):
        result = value * int(m.group(1))

    elif m := DIV_PATTERN.match(command):
        result = value // int(m.group(1))

    elif m := REPLACE_PATTERN.match(command):
        result = int(str(value).replace(m.group(1), m.group(2)))

    elif command == "[oct]":
        result = int(oct(value)[2:])

    elif command == "[bksp]":
        result = value // 10

    else:
        raise RuntimeError("Invalid command")

    return result if result < 10000 else value


def search(values, commands, rounds=None):
    seen = set(values)
    new = set(values)

    n = 0
    while new and (rounds is None or rounds > n):
        new = {r for val in new for com in commands if
            (r := resolve_command(val, com)) not in seen}
        seen |= new
        n += 1

    return seen


def main():
    with open("data/05.txt") as file:
        commands = file.read().split(" ")

    values = {0}
    values = search(values, commands, 3)
    print(sum(values))

    values = search(values, commands)
    print(sum(values))


if __name__ == "__main__":
    main()
