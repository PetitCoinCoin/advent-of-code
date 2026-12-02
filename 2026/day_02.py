from collections import Counter
from pathlib import Path
from time import time

from py_utils.parsers import parse_args

PATTERN = "roygbv"


def get_distance() -> int:
    position = 0
    distance = 0
    for char in data:
        next_position = PATTERN.index(char)
        if next_position > position:
            distance += next_position - position
        else:
            distance += next_position + 6 - position
        position = next_position
    return distance


def go_furthest() -> int:
    counts = Counter(data)
    prev_position = 0
    distance = 0
    for position in (0, 5, 4, 3, 2, 1):
        color = PATTERN[position]
        if counts[color]:
            delta = position - prev_position + (6 if position <= prev_position else 0)
            distance += delta + 6 * max(0, counts[color] - 1)
            prev_position = position
    return distance


if __name__ == "__main__":
    args = parse_args()
    t = time()
    with Path(f"{Path(__file__).parent}/inputs/{Path(__file__).stem}.txt").open("r") as file:
        data = file.read().strip()
    if args.part == 1:
        print(get_distance())
    else:
        print(go_furthest())
    print(time() - t)
