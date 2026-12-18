"""Enclose all Chebyshev node quantities. No solver or BLAS required."""

import sys
from nodes import data, single, settings, R


def verify(t):
    N = settings(data[t][2])[2]
    maxima = None
    for k in range(N):
        row = single(t, k)
        if maxima is None:
            maxima = row
        else:
            maxima = [x.max(y) for x, y in zip(maxima[:-1], row[:-1])] + [
                maxima[-1].min(row[-1])
            ]
    print(t, N, *[str(x.str(9, radius=False)) for x in maxima], flush=True)
    return all(
        x < y
        for x, y in zip(
            maxima,
            [R("2e-10")] * 2 + [R(".000004")] * 2 + [R("2e-7"), R(".00005"), 9, 3, 6],
        )
    ) and maxima[-1] > R(".48")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    results = [
        verify(t)
        for t in (map(int, sys.argv[1:]) if sys.argv[1:] else range(len(data)))
    ]
    assert all(results)
    print("all requested strips passed")
