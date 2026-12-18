"""Two columns throughout [1,6/5], using ball arithmetic."""

from math import factorial
import json
from pathlib import Path
from flint import arb as R, arb_poly as Poly, ctx
from lower import read
from upper import moments

ctx.prec = 832
n = 36
h = 2 * R.pi() / R(3).sqrt()
roots = [(R.pi() * (2 * j + 1) / (2 * n)).cos() for j in range(n)]


def bounds():
    assert R("3.6") < h < R("3.63") and h.sqrt() < R("1.91")
    L = 23
    q = R("2.7") * L**2
    p = 199
    tail = 12 * L * 4 * (1 + 3 * L) * q**p / factorial(p) * (-q / 2 + p * p / q).exp()
    assert q > 2 * p and tail < R("1e-22")
    assert ((2 * p + 2) / R(L) - R("2.7") * (2 * L + 1) / 2).exp() < R(".5")
    K = 1024
    margin = R(2 * sum(i * i for i in range(n))).sqrt() * R.pi() / (2 * K)
    mx = R(0)
    s = [(R.pi() * (2 * j + 1) / (2 * n)).sin() for j in range(n)]
    for i in range(K):
        z = R.pi() * (2 * i + 1) / (2 * K)
        value = (
            abs((n * z).cos()) / n * sum(v / abs(z.cos() - u) for v, u in zip(s, roots))
        )
        mx = mx.max(value + margin)
    assert mx < 4
    print("tail", tail.str(5), "Lebesgue", mx.str(8), flush=True)


def fit(i, coeff):
    assert len(coeff) == 10 and all(
        len(r) == 68 and all(type(v) is int for v in r) for r in coeff
    )
    seq = [Poly([R(z) / 10**16 for z in col]) for col in zip(*coeff)]
    t = Poly([1 + R(".006") * (2 * i + 1), R(".006")])
    F = sum(v * v for v in seq)
    E = sum((6 * (j % 34) + j // 34) * v * v for j, v in enumerate(seq))

    def norm(p):
        return sum(abs(x) for x in p.coeffs())

    assert norm(F - 1) < R("1e-8")
    assert E[0] + norm(E - E[0]) < R(".24")
    scaled = t * t * E
    deriv = scaled.derivative()
    assert deriv[0] + norm(deriv - deriv[0]) < 0
    for A, B, U, _, T, c in read():
        if (1000 + 12 * (i + 1)) ** 2 < 100 * A or (1000 + 12 * i) ** 2 > 100 * B:
            continue
        x = ((R(A) / 10000).sqrt() - t[0]) / t[1]
        assert scaled(x.max(-1)) < R(A) / 10000 * (R(U) / 10**6 - R(".00004"))
    W = Poly([1, 1])
    U = sum(sum(R(abs(z)) / 10**16 for z in row) * W**j for j, row in enumerate(coeff))
    assert U[0] < 2
    a = 2 * R(199 + n).sqrt() * 22 * R(".006") * R("1.91")
    J = Poly([a**k / factorial(k) for k in range(n + 1)])
    err = R(2) ** (1 - n) * (J * U * U)[n] * 1519 * 50
    assert err < R("1e-10")
    e = w = R(0)
    for x in roots:
        _, _, d, m, _ = moments(h * t(x) ** 2, [v(x) for v in seq], 34, 23)
        e = e.max(d)
        w = w.max(m)
    print(i, "interpolation", err.str(4), "e", e.str(5), "w", w.str(5), flush=True)
    assert e < R("4e-6") and w < R("5e-5")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    bounds()
    data = json.loads(Path("columns.json").read_text())
    assert len(data) == 8
    for i, row in enumerate(data):
        fit(i, row)
