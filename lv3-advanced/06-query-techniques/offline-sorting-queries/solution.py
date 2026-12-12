"""정적 수열에서 구간 [l,r)의 k 초과 개수. 직접 실행은 백준 13537."""
import sys

# bundle: fenwick-tree
from pathlib import Path
from runpy import run_path

_path = Path(__file__).resolve().parents[2] / "01-range-query-structures/fenwick-tree/solution.py"
FenwickTree = run_path(str(_path))["FenwickTree"]
# end bundle


def count_greater(values, queries):
    order = sorted(range(len(values)), key=values.__getitem__, reverse=True)
    tree = FenwickTree(len(values))
    answers = [0] * len(queries)
    pos = 0
    for i in sorted(range(len(queries)), key=lambda j: queries[j][2], reverse=True):
        left, right, k = queries[i]
        while pos < len(order) and values[order[pos]] > k:
            tree.add(order[pos], 1)
            pos += 1
        answers[i] = tree.range_sum(left, right)
    return answers


def main():
    read = sys.stdin.readline
    read()
    a = list(map(int, read().split()))
    queries = []
    for _ in range(int(read())):
        left, right, k = map(int, read().split())
        queries.append((left - 1, right, k))
    print(*count_greater(a, queries), sep="\n")


if __name__ == "__main__":
    main()
