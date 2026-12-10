import math
from dataclasses import dataclass
from heapq import heappop, heappush
from pathlib import Path
from time import time

from py_utils.grids import get_next, DELTA
from py_utils.parsers import parse_args


@dataclass
class Region:
    grid: set[tuple[int]]
    robots: set[tuple[int]]
    shelters: set[tuple[int]]
    max_c: int

    @property
    def parts(self) -> int:
        return len(self.robots)

    @property
    def offset(self) -> int:
        return self.max_c // self.parts

    def get_min_instructions(self) -> int:
        return sum(self.find_shelter(robot) for robot in self.robots)

    def find_shelter(self, robot: tuple) -> int:
        seen = {robot: 0}
        queue = []
        heappush(queue, (0, robot))
        while queue:
            instructions, position = heappop(queue)
            if position in self.shelters:
                return instructions
            if seen.get(position, math.inf) < instructions:
                continue
            for next_position in get_next(position):
                if next_position in self.grid and seen.get(next_position, math.inf) > instructions + 1:
                    seen[next_position] = instructions + 1
                    heappush(queue, (instructions + 1, next_position))
        return 0

    def get_min_instructions_for_all(self) -> int:
        """Started with a standard Dijkstra algorithm, which worked but was super slow. Hence the A* version"""
        all_instructions = self.find_shelter_from_all()

        def estimated(state: tuple[tuple[int]]) -> int:
            return max(all_instructions[pos] for pos in state)

        seen = set()
        queue = []
        start = tuple(self.robots)
        heappush(queue, (estimated(start), 0, start))
        while queue:
            _, instructions, robots = heappop(queue)
            if all(position in self.shelters for position in robots):
                return instructions
            if robots in seen:
                continue
            seen.add(robots)
            for dr, dc in DELTA:
                next_robots = tuple(
                    [(rob[0] + dr, rob[1] + dc) if (rob[0] + dr, rob[1] + dc) in self.grid else rob for rob in robots]
                )
                if next_robots not in seen:
                    heappush(queue, (instructions + 1 + estimated(next_robots), instructions + 1, next_robots))
        return 0, seen

    def find_shelter_from_all(self) -> list[dict]:
        return {position: self.find_shelter(position) for position in self.grid}


def parse_input(raw: str) -> Region:
    grid = set()
    robots = set()
    shelters = set()
    for r, line in enumerate(raw.split("\n")):
        for c, char in enumerate(line):
            if char == "#":
                continue
            if char == "@":
                robots.add((r, c))
                char = "."
            elif char == "S":
                shelters.add((r, c))
                char = "."
            grid.add((r, c))
            max_c = c
    return Region(
        grid=grid,
        robots=robots,
        shelters=shelters,
        max_c=max_c + 1,  # last column is #
    )


if __name__ == "__main__":
    args = parse_args()
    t = time()
    with Path(f"{Path(__file__).parent}/inputs/{Path(__file__).stem}.txt").open("r") as file:
        data: list[Region] = [parse_input(block) for block in file.read().strip().split("\n\n")]
    if args.part == 1:
        print(math.prod(region.get_min_instructions() for region in data))
    else:
        print(math.prod(region.get_min_instructions_for_all() for region in data))
    print(time() - t)
