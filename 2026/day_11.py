from contextlib import suppress
from pathlib import Path
from time import time

from py_utils.parsers import parse_args


def get_new_ranges(
    acc_range: range,
    x_ge: int | None,
    x_le: int | None,
    x_g: int | None,
    x_l: int | None,
    rev: callable,
    opposite: bool,
) -> set:
    all_ranges = set()
    if x_ge is not None:
        all_ranges.add(range(max(acc_range.start, x_ge), acc_range.stop))
        if opposite:
            all_ranges.add(range(rev(acc_range.stop - 1), min(rev(acc_range.start - 1), x_l)))
        else:
           all_ranges.add(range(rev(acc_range.start), min(rev(acc_range.stop), x_l)))
    elif x_le is not None:
        all_ranges.add(range(acc_range.start, min(acc_range.stop, x_le + 1)))
        if opposite:
            all_ranges.add(range(max(rev(acc_range.stop - 1), x_g + 1), rev(acc_range.start - 1)))
        else:
            all_ranges.add(range(max(rev(acc_range.start), x_g + 1), rev(acc_range.stop)))
    else:
        print("WTF")
    return {r for r in all_ranges if r.stop - r.start > 0}


def parse_input(raw: str) -> callable:
    splitted = raw.split(" ")
    if splitted[2] != "acc":
        rev = lambda x: int(splitted[2]) - x
        if "<" in raw:
            limit = int(splitted[-1])
            return (
                lambda x: int(splitted[2]) - x if x < limit else x,
                rev,
                lambda x: get_new_ranges(x, limit, None, None, limit, rev, True),
            )
        elif ">" in raw:
            limit = int(splitted[-1])
            return (
                lambda x: int(splitted[2]) - x if x > int(splitted[-1]) else x,
                rev,
                lambda x: get_new_ranges(x, None, limit, limit, None, rev, True),
            )
        else:
            return (lambda x: int(splitted[2]) - x, rev, None)
    else:
        rev = lambda x: x - int(splitted[4])
        if "<" in raw:
            limit = int(splitted[-1])
            return (
                lambda x: int(splitted[4]) + x if x < limit else x,
                rev,
                lambda x: get_new_ranges(x, limit, None, None, limit, rev, False),
            )
        elif ">" in raw:
            limit = int(splitted[-1])
            return (
                lambda x: int(splitted[4]) + x if x > limit else x,
                rev,
                lambda x: get_new_ranges(x, None, limit, limit, None, rev, False),
            )
        else:
            return (lambda x: int(splitted[4]) + x, rev, None)

def merge_ranges(ranges: set[range]) -> set[range]:
    sorted_ranges = sorted(ranges, key=lambda r: r.start)
    remaining_ranges = [sorted_ranges[0]]
    for r in sorted_ranges[1:]:
        if r.start <= remaining_ranges[-1].stop:
            remaining_ranges[-1] = range(remaining_ranges[-1].start, r.stop)
        else:
            remaining_ranges.append(r)
    return set(remaining_ranges)

if __name__ == "__main__":
    args = parse_args()
    t = time()
    with Path(f"{Path(__file__).parent}/inputs/{Path(__file__).stem}.txt").open("r") as file:
        data = [parse_input(line) for line in file.read().strip().split("\n")]
    acc = 2026
    if args.part == 1:
        for instruction, _, _ in data:
            acc = instruction(acc)
        print(acc)
    else:
        accs = {range(acc, acc + 1)}
        cond = 0
        for items in data[::-1]:
            _, rev_instruction, conditional = items
            if conditional is not None:
                cond += 1
                new_accs = set()
                for acc in accs:
                    new_accs |= conditional(acc)
                accs = merge_ranges(new_accs)
            else:
                accs = {range(min(rev_instruction(acc.start), rev_instruction(acc.stop - 1)), max(rev_instruction(acc.start - 1), rev_instruction(acc.stop))) for acc in accs}
        print(sum(acc.stop - acc.start for acc in accs))
    print(time() - t)
