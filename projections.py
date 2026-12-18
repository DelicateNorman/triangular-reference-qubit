"""Additional finite checks by translating Bargmann polynomials, not Laguerre sums."""

from pathlib import Path
import json
from math import factorial
from flint import acb, acb_poly as Poly, arb as R, ctx

ctx.prec = 1536
d = json.loads(Path("trial.json").read_text())
fac = [factorial(i) for i in range(518)]
h = 2 * R.pi() / R(3).sqrt()
p = [R(x) / 10**17 for x in d["u"]]
q = [R(x) / 10**17 for x in d["v"]]


def make(v, sector):
    return Poly(
        [v[i // 6] / R(fac[i]).sqrt() if i % 6 == sector else 0 for i in range(518)]
    )


def shift(f, g, z):
    a = f(Poly([z.conjugate(), 1]))
    b = g(Poly([-z.conjugate(), 1]))
    return (-(abs(z) ** 2) / 2).exp() * sum(
        fac[i] * a[i].conjugate() * b[i] for i in range(min(len(a), len(b)))
    )


def test():
    polys = []
    masses = []
    f = []
    for j, v in enumerate([p, q]):
        m = sum(x * x for x in v)
        assert m > R(".18")
        assert v[0] / m.sqrt() > R(".993")
        assert (
            sum(x * x * (12 * i + 1 + 2 * j) for i, x in enumerate(v)) / m
            < R("1.8") ** 2
        )
        g = make(v, j)
        polys.append(g)
        masses.append(m)
        f.append(shift(g, g, acb(h.sqrt())).real / m)
    print("weights", *(m.str(14) for m in masses))
    print("diagonal shifts", *(x.str(11) for x in f))

    assert R(".18736955") < masses[1] < R(".18736956")
    assert R(".11") < f[0] < R(".12") and -R(".52") < f[1] < -R(".51")
    # Determinant divided by Frobenius norm is a lower singular bound.
    det2 = 6 * masses[0] * masses[1] * (f[0] - f[1]) ** 2
    frob2 = sum((1 + 6 * x * x) * y for x, y in zip(f, masses))
    assert det2 / frob2 > R(".51") ** 2
    entry = shift(*polys, acb(h.sqrt())) / (masses[0] * masses[1]).sqrt()
    print(
        "cross",
        entry.real.str(14),
        "lower singular bound",
        (det2 / frob2).sqrt().str(10),
    )
    assert abs(entry) > R(".15")
    # Independent overlap checks at non-real displacements.
    for i, j in [(1, 0), (0, 1), (1, 1), (2, 1), (3, 2), (7, 3)]:
        z = h.sqrt() * acb(R(i) + R(j) / 2, R(3).sqrt() * j / 2)
        a = sum(shift(g, g, z) for g in polys)
        print(i, j, "joint overlap", a.str(5))
        assert abs(a) < R("1e-10")
    # Check the radial derivative at three shells by acting with its generator.
    for i, j in [(1, 0), (1, 1), (2, 1)]:
        z = h.sqrt() * acb(R(i) + R(j) / 2, R(3).sqrt() * j / 2)
        deriv = sum(
            shift(g, Poly([0, z]) * g - g.derivative() * z.conjugate(), z)
            for g in polys
        )
        print(i, j, "generator", deriv.str(12))
    # Oscillator level 2, using a different orbit enumeration.
    w = {(i, j): R(c) / 10**17 for i, j, c in d["potential"]}
    elem = R(5) - R(d["E"]) / 10**17
    for a in range(-15, 16):
        for b in range(-15, 16):
            i, j = a, b
            for _ in range(6):
                if i >= 0 and j >= 0:
                    t = h * (i * i + j * j + i * j)
                    elem += (
                        w.get((max(i, j), min(i, j)), 0)
                        * (-t / 2).exp()
                        * (1 - 2 * t + t * t / 2)
                    )
                    break
                i, j = -j, i + j
    print("second level", elem.str(14))
    assert elem > R("3.767")


if __name__ == "__main__":
    test()
