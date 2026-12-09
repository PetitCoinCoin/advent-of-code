from copy import deepcopy
from pathlib import Path
from time import time

from py_utils.grids import DELTA, pprint
from py_utils.parsers import parse_args, parse_grid_of_char

MICROSECS = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
    ".": 0,
    "#": 0,
}


DIRECTIONS = {
    "F": {
        (0, 1): "-7J",
        (1, 0): "|JL"
    },
    "J": {
        (0, -1): "-LF",
        (-1, 0): "|7F"
    },
    "L":  {
        (0, 1): "-7J",
        (-1, 0): "|7F"
    },
    "7":  {
        (0, -1): "-LF",
        (1, 0): "|JL"
    },
    "-":  {
        (0, -1): "-LF",
        (0, 1): "-7J"
    },
    "|":  {
        (-1, 0): "|7F",
        (1, 0): "|JL"
    },
}


def find_traces(grid: dict) -> None:
    found = set()
    prev_len = -1
    while prev_len != len(found):
        prev_len = len(found)
        for position, char in grid.items():
            if char != ".":
                continue
            r, c = position
            if grid.get((r, c + 1), "#") in "-7J":
                if grid.get((r, c - 1), "#") in "-FL":
                    found.add(position)
                    grid[position] = "-"
                elif grid.get((r - 1, c), "#") in "|F7":
                    found.add(position)
                    grid[position] = "L"
                elif grid.get((r + 1, c), "#") in "|JL":
                    found.add(position)
                    grid[position] = "F"
                elif grid.get((r - 1, c), "#") in "-JL#" and grid.get((r, c - 1), "#") !=  ".":
                    found.add(position)
                    grid[position] = "F"
                elif grid.get((r + 1, c), "#") in "-7F#" and grid.get((r, c - 1), "#") !=  ".":
                    found.add(position)
                    grid[position] = "L"
            elif grid.get((r, c - 1), "#") in "-FL":
                if grid.get((r - 1, c), "#") in "|F7":
                    found.add(position)
                    grid[position] = "J"
                elif grid.get((r + 1, c), "#") in "|JL":
                    found.add(position)
                    grid[position] = "7"
                elif grid.get((r - 1, c), "#") in "-JL#" and grid.get((r, c + 1), "#") !=  ".":
                    found.add(position)
                    grid[position] = "7"
                elif grid.get((r + 1, c), "#") in "-7F#" and grid.get((r, c + 1), "#") !=  ".":
                    found.add(position)
                    grid[position] = "J"
            elif grid.get((r + 1, c), "#") in "|JL":
                if grid.get((r - 1, c), "#") in "|F7":
                    found.add(position)
                    grid[position] = "|"
                elif grid.get((r, c - 1), "#") in "|J7#" and grid.get((r - 1, c), "#") !=  ".":
                    found.add(position)
                    grid[position] = "F"
                elif grid.get((r, c + 1), "#") in "|FL#" and grid.get((r - 1, c), "#") !=  ".":
                    found.add(position)
                    grid[position] = "7"
            elif grid.get((r - 1, c), "#") in "|F7":
                if grid.get((r, c - 1), "#") in "|J7#" and grid.get((r + 1, c), "#") !=  ".":
                    found.add(position)
                    grid[position] = "L"
                elif grid.get((r, c + 1), "#") in "|FL#" and grid.get((r + 1, c), "#") !=  ".":
                    found.add(position)
                    grid[position] = "J"
            if grid.get((r, c + 1), "#") in "|FL#":
                if grid.get((r, c - 1), "#") in "|7J#":
                    found.add(position)
                    grid[position] = "|"
                elif grid.get((r - 1, c), "#") in "-#LJ":
                    found.add(position)
                    grid[position] = "7"
                elif grid.get((r + 1, c), "#") in "-#7F":
                    found.add(position)
                    grid[position] = "J"
            elif grid.get((r, c - 1), "#") in "|7J#":
                if grid.get((r - 1, c), "#") in "-#LJ":
                    found.add(position)
                    grid[position] = "F"
                elif grid.get((r + 1, c), "#") in "-#7F":
                    found.add(position)
                    grid[position] = "L"
            elif grid.get((r + 1, c), "#") in "-F7#":
                if grid.get((r - 1, c), "#") in "-LJ#":
                    found.add(position)
                    grid[position] = "-"


def repair() -> None:
    impossible = {}
    prev_length = -1
    remaining = {pos for pos, char in data.items() if char == "."}
    while prev_length != len(remaining):
        prev_length = len(remaining)
        for position in remaining:
            char = data[position]
            if char != ".":
                continue
            for component in (candidates := possible_components(position, data)):
                grid = deepcopy(data)
                grid[position] = component
                find_traces(grid)
                if has_loop_or_error(grid, position):
                    impossible[position] = impossible.get(position, set()) | {component}
            diff = set(candidates) - impossible.get(position, set())
            if len(diff) == 1:
                data[position] = diff.pop()
                find_traces(data)
        remaining = {p for p in remaining if data[p] == "."}


def possible_components(position: tuple[int], grid: dict) -> str:
    r, c = position
    known_next = {(dr, dc) for dr, dc in DELTA if grid.get((r + dr, c + dc), "#") != "."}
    if not len(known_next):
        return "-|7FLJ"
    if (0, 1) in known_next:
        if grid.get((r, c + 1), "#") in "-J7":
            if len(known_next) == 1:
                return "-FL"
            if (0, -1) in known_next:
                return "FL"
            if (-1, 0) in known_next:
                return "-F"
            return "-L"
        else:
            if len(known_next) == 1:
                return "|7J"
            if (0, -1) in known_next:
                return "7J"
            if (-1, 0) in known_next:
                return "|J"
            return "|7"
    if (0, -1) in known_next:
        if grid.get((r, c - 1), "#") in "-FL":
            if len(known_next) == 1:
                return "-7J"
            if (0, 1) in known_next:
                return "7J"
            if (-1, 0) in known_next:
                return "-7"
            return "-J"
        else:
            if len(known_next) == 1:
                return "|FL"
            if (0, 1) in known_next:
                return "FL"
            if (-1, 0) in known_next:
                return "|L"
            return "|F"
    if (1, 0) in known_next:
        if grid.get((r + 1, c), "#") in "|JL":
            if len(known_next) == 1:
                return "|F7"
            if (-1, 0) in known_next:
                return "F7"
            if (0, -1) in known_next:
                return "|F"
            return "|7"
        else:
            if len(known_next) == 1:
                return "-LJ"
            if (-1, 0) in known_next:
                return "LJ"
            if (0, -1) in known_next:
                return "-J"
            return "-L"
    if (-1, 0) in known_next:
        if grid.get((r - 1, c), "#") in "|7F":
            if len(known_next) == 1:
                return "|JL"
            if (1, 0) in known_next:
                return "JL"
            if (0, -1) in known_next:
                return "|L"
            return "|J"
        else:
            if len(known_next) == 1:
                return "-7F"
            if (1, 0) in known_next:
                return "7F"
            if (0, -1) in known_next:
                return "-7"
            return "-F"


def has_loop_or_error(grid: dict, start: tuple = (0, 0)) -> bool:
    seen = {start}
    r, c = start
    previous_pos = (-1, -1)
    while next_pos:=next((
        (r + d[0], c + d[1])
        for d, chars in DIRECTIONS[grid[(r, c)]].items()
        if grid.get((r + d[0], c + d[1]), "#") in chars and (r + d[0], c + d[1]) != previous_pos
        ),
        None
    ):
        if next_pos in seen:
            if any(char == "." for char in grid.values()) or len(seen) < sum(char != "#" for char in grid.values()):
                return True
            return next_pos != start
        seen.add(next_pos)
        previous_pos = (r, c)
        r, c = next_pos
    if any(char == "." for char in grid.values()):
        return False
    return len(seen) < sum(char != "#" for char in grid.values())


def position_factor(r: int, c: int) -> int:
    return r + 1000 * c


if __name__ == "__main__":
    args = parse_args()
    t = time()
    with Path(f"{Path(__file__).parent}/inputs/{Path(__file__).stem}.txt").open("r") as file:
        data, max_r, max_c = parse_grid_of_char(file.read().strip().split("\n"))

    find_traces(data)
    if args.part == 2:
        repair()
    print(sum(
        MICROSECS[char] * (1 + position_factor(*position))
        for position, char in data.items()
    ))
    print(time() - t)
