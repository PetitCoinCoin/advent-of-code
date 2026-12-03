from pathlib import Path
from time import time

from py_utils.parsers import parse_args, parse_grid_of_char


def count_squares(tree: tuple[int], *, can_be_rotated: bool) -> int:
    tr, tc = tree
    max_dr = max_r - tr if can_be_rotated else 1
    return sum(
        (tr + dr, tc + dc) in data and (tr + dc, tc - dr) in data and (tr + dr + dc, tc + dc - dr) in data
        for dr in range(max_dr)
        for dc in range(1, max_c - tc)
    )


if __name__ == "__main__":
    args = parse_args()
    t = time()
    with Path(f"{Path(__file__).parent}/inputs/{Path(__file__).stem}.txt").open("r") as file:
        data, max_r, max_c = parse_grid_of_char(file.read().strip().split("\n"), keep_only="#")
    print(sum(count_squares(tree, can_be_rotated=args.part == 2) for tree in data.keys()))
    print(time() - t)
