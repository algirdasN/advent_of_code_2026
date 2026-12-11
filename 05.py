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


def run_round(values, commands):
    new_values = set(values)
    for val in values:
        for com in commands:
            new_values.add(resolve_command(val, com))

    return new_values


def main():
    with open("data/05.txt") as file:
        commands = file.read().split(" ")

    values = {0}
    for i in range(3):
        values = run_round(values, commands)

    print(sum(values))

    last_count = 0
    while last_count != len(values):
        last_count = len(values)
        values = run_round(values, commands)

    print(sum(values))


if __name__ == "__main__":
    main()
