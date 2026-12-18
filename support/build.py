"""Find integer trials; solving and fitting are not part of the proof."""

import numpy as np
import json
from search import solve

Q = 10**13
knot = 21325856593343
scale = 10**16


def grid():
    for a, b, m, n, K, mix in [
        (19040000000000, knot, 8, 44, 43, True),
        (knot, 22500000000000, 5, 36, 31, False),
        (22500000000000, 26000000000000, 12, 28, 22, False),
    ]:
        for i in range(m):
            yield (a + (b - a) * i // m, a + (b - a) * (i + 1) // m, n, K, mix)


def build(a, b, n, K, mix):
    x = np.cos((np.arange(13) + 0.5) * np.pi / 13)
    vals = []
    for s in x:
        u, v, c, r, E, F = solve((a + b + s * (b - a)) / (2 * Q), n, K, mix)
        vals.append(np.r_[u, v, c, r, E, E if mix else F])
    w = np.linalg.solve(np.polynomial.polynomial.polyvander(x, 12), np.array(vals))
    return [[int(round(x * scale)) for x in row] for row in w]


if __name__ == "__main__":
    out = []
    for i, params in enumerate(grid()):
        w = build(*params)
        print(
            i,
            params[:2],
            "constant",
            np.array(w[0][-3:]) / scale,
            "highest term",
            max(map(abs, w[-1])) / scale,
            flush=True,
        )
        out.append([*params, w])
    with open("generated.json", "w") as f:
        json.dump(out, f)
