"""Point checks via explicit displaced columns instead of squaring the potential."""

import json
from math import factorial
from pathlib import Path
from flint import arb as B, ctx

ctx.prec = 1152
limit = 1212
fac = [B(factorial(n)).sqrt() for n in range(limit)]
data = json.loads(Path("data.json").read_text())


def point(i, s):
    A, C, n, K, mix, rows = data[i]
    t = (A * (1 - s) + C * (1 + s)) / (2 * 10**13)
    v = [sum(z * (s**j) for j, z in enumerate(col)) / 10**16 for col in zip(*rows)]
    energies = v[-2:]
    u = [B(0) for _ in range(6 * n - 4)]
    for j in range(n):
        u[6 * j] = v[j]
        u[6 * j + 1] = v[n + j]
    pot = sorted(
        [
            (a, b)
            for a in range(1, 9)
            for b in range(a + 1)
            if a * a + a * b + b * b <= K
        ],
        key=lambda p: (p[0] * p[0] + p[0] * p[1] + p[1] * p[1], p[0]),
    )
    assert len(pot) == len(v) - 3 - 2 * n
    out = [B(0)] * limit
    for (a, b), coef in zip(pot, v[2 * n : -3]):
        x = t * t * (a * a + a * b + b * b)
        assert x < 196
        theta = B.atan2(b * B(3).sqrt(), 2 * a + b)
        c = coef * (6 if not b or a == b else 12) * (-x / 2).exp()
        for d in range(0, limit, 6):
            z = c * x ** (d // 2) * (theta * d).cos()
            prev, cur = B(0), B(1)
            for j in range(min(len(u), limit - d)):
                if j % 6 < 2:
                    mat = z * cur * fac[j] / fac[j + d]
                    out[j + d] += mat * u[j]
                    if d and j + d < len(u):
                        out[j] += mat * u[j + d]
                prev, cur = cur, ((2 * j + 1 + d - x) * cur - (j + d) * prev) / (j + 1)
    for j, x in enumerate(u):
        if j % 6 < 2:
            out[j] += (2 * j + 1 - energies[j % 6]) * x
    for h in [0, 1]:
        assert sum(z * z for z in out[h::6]) < B("4e-6") ** 2
        dot = sum(out[j] * u[j] for j in range(h, len(u), 6))
        assert abs(dot) < B("1e-9")
        # Wrong eigenvalue must fail even in the projection.
        assert abs(dot + B(".0001") * sum(z * z for z in u[h::6])) > B(".00009")
    print(
        i,
        "direct compressed residual",
        sum(z * z for z in out).sqrt().str(7),
        flush=True,
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    s = B("1.5")
    tail = (
        260 * s ** (259 - limit) * ((s - 1) * (196 + 2 * (259 * 196 / s).sqrt())).exp()
    )
    print("tail squared", tail.str(7), flush=True)
    assert tail < B("1e-30")
    for j in [0, 2, 7, 8, 13, 24]:
        point(j, B(1) if j == 7 else B(-1) if j == 8 else B(2) / 7)
