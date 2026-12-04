from pathlib import Path
from time import time

from py_utils.parsers import parse_args


def get_minimum_instruction(code: str) -> int:
    if len(set(code)) == 1:
        return 1

    while code.endswith("?"):
        code = code[:-1]

    if "?" not in code:
        return len(find_sub_code(code))

    if len(set(code)) <= 2:
        return 1
    return find_smallest(code)


def find_sub_code(code: str) -> str:
    code_length = len(code)
    for i in range(len(set(code)), code_length):
        rep = code_length // i
        if code[:i] * rep == code[: rep * i] and code[:i].startswith(code[rep * i :]):
            return code[:i]
    return code


def find_smallest(code: str) -> int:
    possible_char = set(code)
    possible_char.remove("?")
    indexes = [i for i, char in enumerate(code) if char != "?"]
    for i in range(len(possible_char), len(code)):
        if all(code[idx] == code[idx % i] or code[idx % i] == "?" for idx in indexes):
            if any(
                idx % i == other_idx % i and code[idx] != code[other_idx]
                for j, idx in enumerate(indexes[1:], 1)
                for other_idx in indexes[:j]
            ):
                continue
            return i
    return len(code)


if __name__ == "__main__":
    args = parse_args()
    t = time()
    with Path(f"{Path(__file__).parent}/inputs/{Path(__file__).stem}.txt").open("r") as file:
        data = file.read().strip().split("\n")
    if args.part == 1:
        print(sum(get_minimum_instruction(code) for code in data))
    else:
        print(get_minimum_instruction("".join(data)))
    print(time() - t)
