import functools
import re

DIGIT_PATTERN = re.compile(r"\[(\d)]")
MULT_PATTERN = re.compile(r"\[\*(\d)]")
DIV_PATTERN = re.compile(r"\[/(\d)]")
REPLACE_PATTERN = re.compile(r"\[(\d)->(\d)]")


@functools.lru_cache()
def resolve_command(value, command):
    if m := DIGIT_PATTERN.match(command):
        return value * 10 + int(m.group(1))

    if m := MULT_PATTERN.match(command):
        return value * int(m.group(1))

    if m := DIV_PATTERN.match(command):
        return value // int(m.group(1))

    if m := REPLACE_PATTERN.match(command):
        return int(str(value).replace(m.group(1), m.group(2)))

    if command == "[oct]":
        return int(oct(value)[2:])

    if command == "[bksp]":
        return value // 10

    raise RuntimeError("Invalid command")


def run_round(values, commands):
    new_values = set()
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


if __name__ == "__main__":
    main()
