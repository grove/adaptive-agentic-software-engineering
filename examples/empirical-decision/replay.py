"""Compare FIFO and LRU miss counts on an explicit read-only access trace."""

import argparse
from collections import OrderedDict
import json
from pathlib import Path


def count_misses(trace: list[str], capacity: int, policy: str) -> int:
    if capacity < 1 or not trace or policy not in ("fifo", "lru"):
        raise ValueError("positive capacity, nonempty trace and fifo/lru required")
    cache: OrderedDict[str, None] = OrderedDict()
    misses = 0
    for key in trace:
        if key in cache:
            if policy == "lru":
                cache.move_to_end(key)
            continue
        misses += 1
        if len(cache) == capacity:
            cache.popitem(last=False)
        cache[key] = None
    return misses


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path, help="whitespace-separated read keys")
    parser.add_argument("--capacity", type=int, required=True)
    args = parser.parse_args()
    try:
        trace = args.trace.read_text(encoding="utf-8").split()
        counts = {
            policy: count_misses(trace, args.capacity, policy)
            for policy in ("fifo", "lru")
        }
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps({"accesses": len(trace), "capacity": args.capacity,
                      "misses": counts}, sort_keys=True))


if __name__ == "__main__":
    main()
