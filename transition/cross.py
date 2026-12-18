"""Complex polynomial test for radial derivatives, moments and negative controls."""

import json
from math import factorial
from pathlib import Path
from flint import acb_poly as P, arb as R, acb, ctx

ctx.prec = 2048
fac = [factorial(j) for j in range(660)]


def shift(f, g, z):
    a = f(P([z.conjugate(), 1]))
    b = g(P([-z.conjugate(), 1]))
    return (-(abs(z) ** 2) / 2).exp() * sum(
        fac[j] * a[j].conjugate() * b[j] for j in range(min(len(a), len(b)))
    )


def test(record, scale, s):
    A, B, n, K, mix, rows = record
    t = (A * (1 - s) + B * (1 + s)) / (2 * 10**13)
    v = [sum(x * s**j for j, x in enumerate(col)) / scale for col in zip(*rows)]
    Z = P([0, 1])
    f, g = [
        P(
            [
                v[i * n + k // 6] / R(fac[k]).sqrt() if k % 6 == i else R(0)
                for k in range(6 * n - 4)
            ]
        )
        for i in (0, 1)
    ]
    for a, b in [(1, 0), (2, 1), (4, 2), (7, 1)]:
        z = t * acb(R(2 * a + b) / 2, R(3).sqrt() * b / 2)
        assert abs(shift(f, f, z)) < R("1e-10")
    z = t * acb(R("1.5"), R(3).sqrt() / 2)
    d = shift(f, z * Z * g - z.conjugate() * g.derivative(), z)
    a = shift(Z * f, Z * g, z) - shift(f.derivative(), g.derivative(), z)
    b = shift(f, g, z)
    assert abs(d - (a - b)) < R("1e-70") and abs(d - a) > R("1e-6")
    assert abs(shift(f, g, acb(t))) > R(".15")
    assert abs(shift(f + R(".001") * Z**6, f + R(".001") * Z**6, acb(t))) > R(".001")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    for s in [-1, R(1) / 3, 1]:
        test(json.loads(Path("trial.json").read_text()), 10**18, R(s))
    test(json.loads(Path("point.json").read_text()), 10**21, R(0))
    print(
        "four inputs, 16 moment checks, four radial identities and eight rejected alterations"
    )
