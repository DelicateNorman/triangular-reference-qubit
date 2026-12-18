"""Separate tests of the mixture, cross moment and orbit conventions."""

from math import factorial
from pathlib import Path
import json
from flint import arb as R, acb, acb_poly as Poly, ctx

ctx.prec = 1216
fac = [factorial(j) for j in range(260)]


def shift(f, g, z):
    x = f(Poly([z.conjugate(), 1]))
    y = g(Poly([-z.conjugate(), 1]))
    return (-(abs(z) ** 2) / 2).exp() * sum(
        fac[i] * x[i].conjugate() * y[i] for i in range(min(len(x), len(y)))
    )


def check(j, row):
    left, right, n, K, mix, coeff = row
    t = R(left + right) / (2 * 10**13)
    entries = [R(q) / 10**16 for q in coeff[0]]
    pair = []
    for i in (0, 1):
        v = entries[n * i : n * (i + 1)]
        s = sum(y * y for y in v)
        pair.append(
            Poly(
                [
                    v[k // 6] / (s * fac[k]).sqrt() if k % 6 == i else 0
                    for k in range(6 * n - 4)
                ]
            )
        )
    r = entries[-3]
    f, g = pair
    c = shift(f, g, acb(t))
    assert abs(c) > R(".075")
    h = acb(R(".5"), R(3).sqrt() / 2)
    assert abs(shift(f, g, h * t) - c * h.conjugate()) < R("1e-90")
    x = shift(f, f, acb(t))
    y = shift(g, g, acb(t))
    assert (x - y).real * R(6).sqrt() > R(".45")
    assert abs((1 - r) * x + r * y) < R("1e-6")
    # Wrong mixing weight violates the nearest constraint.
    assert abs((1 - r - R(".001")) * x + (r + R(".001")) * y) > R(".0001")
    for a, b in [(1, 1), (2, 1), (4, 2)]:
        z = t * (a + b * h)
        assert abs((1 - r) * shift(f, f, z) + r * shift(g, g, z)) < R("1e-6")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    rows = json.loads(Path("data.json").read_text())
    for j, row in enumerate(rows):
        check(j, row)
    print(
        len(rows),
        "strip centers; 100 mixed moments; 25 cross rotations; 25 wrong weights rejected",
    )
