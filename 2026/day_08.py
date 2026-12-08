import math
from pathlib import Path
from time import time

from py_utils.parsers import parse_args

def parse_input(raw: list[str]) -> tuple:
    return (
        raw[0].split(": ")[-1],
        int(raw[1].split(": ")[-1]),
        int(raw[2].split(": ")[-1])
    )

def iterate(cpt: int, pwd: str) -> str:
    """Of course it wouldn't work for part 2.
    Keeping it for posterity."""
    return pwd[1:] + "".join(reversed(pwd[:cpt]))

def get_pwd(rnd: int) -> str:
    if rnd in pwd:
        return pwd[rnd]
    if init_length - rnd + 1 >= rnd:
        pwd[rnd] = "".join(reversed(seed[rnd - 1:rnd - 1 + rnd]))
        return pwd[rnd]
    if rnd <= init_length:
        remaining_length = rnd - (init_length - (rnd - 1))
        remaining = ""
        i = 1
        while len(remaining) < remaining_length:
            remaining += get_pwd(i)
            i += 1
        pwd[rnd] = "".join(reversed((seed[rnd - 1:] + remaining)[:rnd]))
        return pwd[rnd]
    else:
        local_start = rnd - init_length
        n_start = math.ceil((- 1 + math.sqrt(1 + 8 * local_start)) / 2)
        diff_start = n_start * (n_start + 1) // 2 - local_start
        local_end = local_start + rnd - 1
        n_end = math.ceil((- 1 + math.sqrt(1 + 8 * local_end)) / 2)
        diff_end = rnd - (1 + diff_start + (n_end - 1 + n_start + 1) * (n_end - 1 - (n_start + 1) + 1) // 2)
        pwd[rnd] = "".join(reversed(get_pwd(n_start)[-1 - diff_start:] + "".join(get_pwd(r) for r in range(n_start + 1, n_end)) + get_pwd(n_end)[:diff_end]))
        return pwd[rnd]

if __name__ == "__main__":
    args = parse_args()
    t = time()
    with Path(f"{Path(__file__).parent}/inputs/{Path(__file__).stem}.txt").open("r") as file:
        seed, start, length = parse_input(file.read().strip().split("\n"))
    init_length = len(seed)
    pwd = {}
    if args.part == 2:
        start += 100000000000000
    start -= init_length
    # The password start will exist after n round with n like:
    # n * (n + 1) / 2 = start
    # which leads to n = (- 1 + sqrt(1 + 8 * start)) / 2
    n = math.ceil((- 1 + math.sqrt(1 + 8 * start)) / 2)
    block_pwd = get_pwd(n)
    offset = start - (n - 1) * n // 2
    print(block_pwd[offset - 1:offset - 1 + length])
    print(time() - t)
