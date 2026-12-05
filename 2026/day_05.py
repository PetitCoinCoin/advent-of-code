from copy import deepcopy
from itertools import product
from pathlib import Path
from time import time

from py_utils.parsers import parse_args


def get_number(start: str, instructions: list) -> int:
    nb = start
    for instr in instructions:
        numbers.add(int(nb))
        if instr.isdigit():
            if not int(nb):
                nb = instr
            else:
                if len(nb) + len(instr) > 4:
                    continue
                nb += instr
        elif instr.startswith("*"):
            res = str(int(nb) * int(instr[1:]))
            nb = res if len(res) <= 4 else nb
        elif instr.startswith("/"):
            nb = str(int(nb) // int(instr[1:]))
        elif "->" in instr:
            res = nb.replace(instr.split("->")[0], instr.split("->")[1])
            nb = res if len(res) <= 4 else nb
        elif instr == "oct":
            res = str(oct(int(nb)))[2:] if int(nb) else "0"
            nb = res if len(res) <= 4 else nb
        else:  # bksp
            nb = nb[:-1]
            if not nb:
                nb = "0"
    return int(nb)


if __name__ == "__main__":
    args = parse_args()
    t = time()
    with Path(f"{Path(__file__).parent}/inputs/{Path(__file__).stem}.txt").open("r") as file:
        data = [item[1:-1] for item in file.read().strip().split(" ")]
    numbers = set()
    for p in product(data, repeat=3):
        numbers.add(get_number("0", p))
    if args.part == 1:
        print(sum(numbers))
    else:
        old_numbers = {0}
        while len(numbers) > len(old_numbers):
            diff = numbers - old_numbers
            old_numbers = deepcopy(numbers)
            for start in diff:
                for p in product(data, repeat=3):
                    numbers.add(get_number(str(start), p))
        print(sum(numbers))
    print(time() - t)
