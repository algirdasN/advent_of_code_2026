import re
from abc import ABC, abstractmethod


class Resolver(ABC):
    @abstractmethod
    def resolve(self):
        pass


class LocationResolver(Resolver):
    def __init__(self, name, x, y):
        self.name = name
        self.location = (int(x), int(y))

    def resolve(self):
        return self.location


class OffsetResolver(Resolver):
    def __init__(self, name, x, y, anchor_name):
        self.name = name
        self.x_offset = int(x)
        self.y_offset = int(y)
        self.anchor_name = anchor_name

    def resolve(self):
        anchor_x, anchor_y = RESOLVERS[self.anchor_name].resolve()
        return anchor_x + self.x_offset, anchor_y + self.y_offset


class BetweenResolver(Resolver):
    def __init__(self, name, anchor1, anchor2):
        self.name = name
        self.anchor1 = anchor1
        self.anchor2 = anchor2

    def resolve(self):
        anchor1_x, anchor1_y = RESOLVERS[self.anchor1].resolve()
        anchor2_x, anchor2_y = RESOLVERS[self.anchor2].resolve()
        return (anchor1_x + anchor2_x) // 2, (anchor1_y + anchor2_y) // 2


LOCATION_PATTERN = re.compile(r"(.*) is at (\d+),(\d+)")
OFFSET_PATTERN = re.compile(r"(.*) is ([+-]\d+),([+-]\d+) from (.*)")
BETWEEN_PATTERN = re.compile(r"(.*) is between (.*) and (.*)")

RESOLVERS: dict[str, Resolver] = {}


def main():
    with open("data/07.txt") as file:
        instructions = file.read().splitlines()

    for i in instructions:
        if m := LOCATION_PATTERN.fullmatch(i):
            RESOLVERS[m.group(1)] = LocationResolver(*m.groups())

        elif m := OFFSET_PATTERN.fullmatch(i):
            RESOLVERS[m.group(1)] = OffsetResolver(*m.groups())

        elif m := BETWEEN_PATTERN.fullmatch(i):
            RESOLVERS[m.group(1)] = BetweenResolver(*m.groups())

    print(RESOLVERS["SHOVEL"].resolve())


if __name__ == "__main__":
    main()
