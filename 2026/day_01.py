import operator

from collections import Counter
from functools import reduce
from pathlib import Path
from time import time

from py_utils.parsers import parse_args

if __name__ == "__main__":
    args = parse_args()
    t = time()
    with Path(f"{Path(__file__).parent}/inputs/{Path(__file__).stem}.txt").open("r") as file:
        data = [int(x) for x in file.read().strip().split("\n")]
    counts = Counter(data)
    if args.part == 1:
        of_interest = (x[0] for x in counts.most_common(3))
    else:
        of_interest = (x[0] for x in counts.most_common()[:-3-1:-1])
    print(reduce(operator.mul, of_interest))
    print(time() - t)
