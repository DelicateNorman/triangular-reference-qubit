"""Bargmann translations, scalar budgets and controls."""

import json
from math import factorial
from pathlib import Path
from flint import acb_poly as Poly, acb, arb as R, ctx
from upper import moments, repaired
from lower import read

ctx.prec = 1280
fac = [factorial(i) for i in range(200)]


def pair(c):
    out = []
    for r in range(2):
        out.append(
            Poly(
                [
                    c[34 * r + i // 6] / R(fac[i]).sqrt() if i % 6 == r else 0
                    for i in range(200)
                ]
            )
        )
    return out


def displ(polys, z):
    total = acb(0)
    for p in polys:
        x = p(Poly([z.conjugate(), 1]))
        y = p(Poly([-z.conjugate(), 1]))
        total += sum(fac[i] * x[i].conjugate() * y[i] for i in range(len(p)))
    return total * (-(abs(z) ** 2) / 2).exp()


def main():
    h = 2 * R.pi() / R(3).sqrt()
    points = ((1, 0), (1, 1), (3, 2), (6, 0))
    for i, row in enumerate(json.loads(Path("columns.json").read_text())):
        t = 1 + R(".006") * (2 * i + 1)
        c = [R(x) / 10**16 for x in row[0]]
        E, f, e, w, base = moments(h * t * t, c, 34, 23)
        assert e < R(".000004") and w < R(".00005")
        g = pair(c)
        for (a, b), r in zip(points, base, strict=True):
            z = h.sqrt() * t * acb(R(2 * a + b) / 2, R(3).sqrt() * b / 2)
            assert abs(displ(g, z) - r) < R("1e-90")
        # Corrupt one level in the first column without renormalizing.
        c[1] += R(".003")
        assert abs(displ(pair(c), acb(h.sqrt() * t))) > R(".0001")
    print("32 complex translation checks, eight damaged inputs rejected")
    loss = repaired(R(".24"), R("1.00000001"), R(".000017"), R(".00021")) - R(".24")
    assert loss < R(".00012")
    assert R(".00034") * 10 / 11 - R(".00012") > R(1) / 6000
    for A, B, U, v, T, c in read():
        # A diagonal mixture on levels zero and one falsifies a pure-only claim.
        x = R(U) / 10**6
        assert x > x * x / (2 - x)
        assert A * 11 >= 10 * B
    print("correction at most", loss.str(12), "and scalar comparison passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    main()
