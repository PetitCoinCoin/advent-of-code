from copy import deepcopy
from itertools import product
from pathlib import Path
from time import time

from py_utils.parsers import parse_args


def get_number(nb: str, instr: str) -> int:
    if instr.isdigit():
        if not int(nb):
            return int(instr)
        else:
            if len(nb) + len(instr) > 4:
                return int(nb)
            return int(nb + instr)
    if instr.startswith("*"):
        res = str(int(nb) * int(instr[1:]))
        return int(res) if len(res) <= 4 else int(nb)
    if instr.startswith("/"):
        return int(nb) // int(instr[1:])
    if "->" in instr:
        res = nb.replace(instr.split("->")[0], instr.split("->")[1])
        return int(res) if len(res) <= 4 else int(nb)
    if instr == "oct":
        res = str(oct(int(nb)))[2:] if int(nb) else "0"
        return int(res) if len(res) <= 4 else int(nb)
    # bksp
    nb = nb[:-1]
    if not nb:
        nb = "0"
    return int(nb)


if __name__ == "__main__":
    args = parse_args()
    t = time()
    with Path(f"{Path(__file__).parent}/inputs/{Path(__file__).stem}.txt").open("r") as file:
        data = [item[1:-1] for item in file.read().strip().split(" ")]
    numbers = {0}
    old_numbers = set()
    pushes = 0
    while len(numbers) > len(old_numbers):
        pushes += 1
        diff = numbers - old_numbers
        old_numbers = deepcopy(numbers)
        for start in diff:
            for instr in data:
                numbers.add(get_number(str(start), instr))
        if args.part == 1 and pushes == 3:
            break
    print(sum(numbers))
    print(time() - t)
