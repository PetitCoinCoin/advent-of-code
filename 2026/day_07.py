from pathlib import Path
from time import time
import sympy as sp

from py_utils.parsers import parse_args


def find_shovel(raw: list[str]) -> None:
    seen = set()
    prev_len = -1
    while len(data) != prev_len:
        prev_len = len(data)
        for line in raw:
            splitted = line.split(" ")
            if splitted[0] in data:
                continue
            if "is at" in line:
                data[line.split(" is at ")[0]] = tuple([int(x) for x in line.split(" is at ")[1].split(",")])
                seen.add(line)
            elif "from" in splitted and splitted[-1] in data:
                src = data[splitted[-1]]
                delta = tuple([int(x) for x in splitted[2].split(",")])
                data[splitted[0]] = (src[0] + delta[0], src[1] + delta[1])
                seen.add(line)
            elif "between" in splitted and splitted[-1] in data and splitted[-3] in data:
                a1 = data[splitted[-1]]
                a2 = data[splitted[-3]]
                data[splitted[0]] = ((a1[0] + a2[0]) // 2, (a1[1] + a2[1]) // 2)
                seen.add(line)
        raw = [line for line in raw if line not in seen]


def solve_system(raw: list[str], symbols: list) -> dict:
    eq = []
    for i, line in enumerate(raw):
        splitted = line.split(" ")
        if "from" in splitted:
            ukn_from = unknowns[splitted[0]]
            ukn_src = unknowns[splitted[-1]]
            delta = tuple([int(x) for x in splitted[2].split(",")])
            for i in (0, 1):
                eq.append(
                    sp.Eq(
                        symbols[i * len(unknowns) + ukn_from] - symbols[i * len(unknowns) + ukn_src],
                        delta[i],
                    )
                )
        elif "between" in splitted:
            ukn_mid = unknowns[splitted[0]]
            ukn_1 = unknowns[splitted[-3]]
            ukn_2 = unknowns[splitted[-1]]
            for i in (0, 1):
                eq.append(
                    sp.Eq(
                        2 * symbols[i * len(unknowns) + ukn_mid]
                        - symbols[i * len(unknowns) + ukn_1]
                        - symbols[i * len(unknowns) + ukn_2],
                        0,
                    )
                )
        else:
            ukn = unknowns[splitted[0]]
            pos = tuple([int(x) for x in splitted[-1].split(",")])
            for i in (0, 1):
                eq.append(sp.Eq(symbols[i * len(unknowns) + ukn], pos[i]))
    return sp.solve(eq, *symbols, dict=True)


if __name__ == "__main__":
    args = parse_args()
    t = time()
    data = {}
    seen = set()
    with Path(f"{Path(__file__).parent}/inputs/{Path(__file__).stem}.txt").open("r") as file:
        raw = file.read().strip().split("\n")
    if args.part == 1:
        find_shovel(raw)
        print(f"{data['SHOVEL'][0]},{data['SHOVEL'][1]}")
    else:
        unknowns = {}
        for line in raw:
            for item in line.split(" "):
                if item.isupper() and item not in unknowns:
                    unknowns[item] = len(unknowns)

        symbols = sp.symbols(
            ", ".join(f"x_{u}" for u in unknowns.keys()) + ", " + ", ".join(f"y_{u}" for u in unknowns.keys())
        )
        result = solve_system(raw, symbols)
        xX = symbols[unknowns["X"]]
        yX = symbols[len(unknowns) + unknowns["X"]]

        print(f"{result[0][xX]},{result[0][yX]}")

    print(time() - t)
