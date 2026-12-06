from pathlib import Path
from time import time

from py_utils.parsers import parse_args


def parse_input(raw: str) -> None:
    parts = raw.split("-")
    for right in parts[1].split(","):
        data[parts[0]] = data.get(parts[0], set()) | {right}
        data[right] = data.get(right, set()) | {parts[0]}


def get_grid() -> list[list[str]]:
    corner = next(k for k, v in data.items() if len(v) == 2)
    dimensions = []
    for wire in data[corner]:
        dim = [corner]
        while wire:
            dim.append(wire)
            wire = next((w for w in data[wire] if w != dim[-2] and len(data[w]) == 3), None)
        wire = next((w for w in data[dim[-1]] if len(data[w]) == 2), None)
        dimensions.append(dim)

    grid = [dimensions[1]]
    for start in dimensions[0][1:]:
        dim = [start]
        for c, up_wire in enumerate(grid[-1][1:], 1):
            wire = next((w for w in data[start] if w != grid[-1][c - 1] and up_wire in data[w]), None)
            if wire:
                dim.append(wire)
                start = wire
            else:
                print("WTF")
        grid.append(dim)
    return grid


def coordinates(target: str, grid: list[list[str]]) -> tuple | None:
    for r, row in enumerate(grid):
        for c, wire in enumerate(row):
            if wire == target:
                return (r, c)
    return None


if __name__ == "__main__":
    args = parse_args()
    t = time()
    data = {}
    with Path(f"{Path(__file__).parent}/inputs/{Path(__file__).stem}.txt").open("r") as file:
        for line in file.read().strip().split("\n"):
            parse_input(line)
    grid = get_grid()
    if args.part == 1:
        middle = len(grid) // 2
        print(grid[middle][middle])
    else:
        aoc_one = (47, 30)
        aoc_two = (29, 59)
        # First solved manually from input's coordinates. Then found a solution programmatically.
        my_coord = {wire: coordinates(wire, grid) for wire in ("1", "2", "2026")}
        aoc_dx = aoc_two[0] - aoc_one[0]
        aoc_dy = aoc_two[1] - aoc_one[1]
        my_dx = my_coord["2"][0] - my_coord["1"][0]
        my_dy = my_coord["2"][1] - my_coord["1"][1]
        if abs(aoc_dx) == abs(my_dx):
            sign_x = my_dx // aoc_dx
            sign_y = my_dy // aoc_dy
            x, y = 0, 1
        else:
            sign_x = my_dy // aoc_dx
            sign_y = my_dx // aoc_dy
            x, y = 1, 0
        year_dx = my_coord["2026"][x] - my_coord["1"][x]
        year_dy = my_coord["2026"][y] - my_coord["1"][y]
        print(f"{aoc_one[0] + year_dx * sign_x},{aoc_one[1] + year_dy * sign_y}")
    print(time() - t)
