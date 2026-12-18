"""Tighter one-point estimate. Run separately after uniform.py."""

from pathlib import Path
import json
from uniform import R, T, u, v, pot, E, nodes, reps, orbit
from math import factorial


def main():
    point = json.loads(Path("point.json").read_text())
    A = 21325856593343
    assert point[:5] == [A, A, 110, 112, False]
    assert len(point[-1]) == 1
    row = point[-1][0]
    assert len(row) == 223 + len(reps(112)) and row[-3] == 0
    assert all(type(z) is int for z in row)
    t = R(A) / 10**13
    s = (t - T[0]) / T[1]
    assert -1 < s < 1
    tup = [R(z) / 10**21 for z in row]
    for h, col in enumerate([u, v]):
        w = tup[110 * h : 110 * (h + 1)]
        err = sum(
            ((12 * j + 2 * h + 1) * (w[j] - (col[j](s) if j < len(col) else 0))) ** 2
            for j in range(110)
        )
        assert err < R("2e-9") ** 2 and sum(abs(z) for z in w) < 2
    d = sum(
        len(orbit(p)) * (z - (pot[p](s) if p in pot else 0)) ** 2
        for p, z in zip(reps(112), tup[220:-3], strict=True)
    )
    assert d + (tup[-2] - E(s)) ** 2 < R("2e-9") ** 2
    assert abs(tup[-1] - tup[-2]) < R("3e-13")
    L = 35
    P = 655
    Z = R("3.4") * L * L
    tail = (
        12 * L * 4 * (1 + 5 * L**2) * Z**P / factorial(P) * (-Z / 2 + P * P / Z).exp()
    )
    assert Z > 2 * P and tail < R("1e-40")
    assert ((2 * P + 3) / R(L) - R("3.4") * (2 * L + 1) / 2).exp() < R(".5")
    nodes.scale = 10**21
    nodes.settings = lambda n: (L, 2560, 1)
    nodes.ctx.prec = 2560
    a = nodes.evaluate(point, R(0))
    print("central point", *(x.str(8) for x in a))
    assert a[2] < R("1e-13") and a[3] < R("2e-13")
    assert a[4] < R("1.1e-14") and a[5] < R("7e-13") and a[8] < 5
    assert R("1e-13") + R("7e-13") + R("32.5") * R("1.1e-14") + tail * 100 < R(
        "1.16e-12"
    )
    assert R("1.16e-12") * 72 < R("8.4e-11")
    assert R("3e-13") + 2 * (R("2e-13") + R("2.24") * R("8.4e-11")) < R("4e-10")
    lower = (2 * R.pi() * R("1.25370029445") / R(3).sqrt()).sqrt()
    upper = (2 * R.pi() * R("1.25370029465") / R(3).sqrt()).sqrt()
    print("t distances", (t - lower).str(10), (upper - t).str(10))
    assert min(t - lower, upper - t) * 5 > R("4e-10")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    main()
