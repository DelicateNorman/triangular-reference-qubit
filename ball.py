"""Ball calculations at area pi. See the proof for every bound."""

from pathlib import Path
from math import factorial
import json
from flint import arb as R, arb_poly as Poly, acb, ctx

ctx.prec = 2304
h = 2 * R.pi() / R(3).sqrt()
data = json.loads(Path("trial.json").read_text())
assert set(data) == {"u", "v", "E", "potential"} and type(data["E"]) is int
for key in ["u", "v"]:
    assert len(data[key]) == 87 and all(type(x) is int for x in data[key])
for i, j, x in data["potential"]:
    assert all(type(t) is int for t in (i, j, x))
    assert 0 <= j <= i and 1 <= i * i + i * j + j * j <= 91
scale = 10**17
energy = R(data["E"]) / scale
pair = tuple([R(x) / scale for x in data[k]] for k in ("u", "v"))
degree = 6 * (len(pair[0]) - 1) + 1
fac = [factorial(i) for i in range(degree + 1)]
roots = [R(f).sqrt() for f in fac]
series = Poly([1 / R(f) for f in fac])


def orbit(j, k):
    pts = set()
    for a, b in ((j, k), (j + k, -k)):
        for _ in range(6):
            pts.add((a, b))
            a, b = -b, a + b
    return pts


def coeff():
    V = {(0, 0): -energy}
    for j, k, x in data["potential"]:
        for p in orbit(j, k):
            assert p not in V
            V[p] = R(x) / scale
    return V


def square(V):
    # Weyl phases at critical area reduce to (-1)^det.
    out = {}
    for (i, j), v in V.items():
        for (a, b), w in V.items():
            p = (i + a, j + b)
            out[p] = out.get(p, 0) + (-v if (i * b - j * a) % 2 else v) * w
    return out


def polynomials():
    result = []
    for d in range(0, degree + 1, 6):
        # Each offset gives correlations with weights 1, the mean
        # oscillator level, and the product of oscillator levels.
        top = degree - d
        rows = [[R(0)] * (top + 1) for _ in range(3)]
        for j, co in enumerate(pair):
            for i in range(len(co) - d // 6):
                n = 6 * i + j
                amp = co[i] * co[i + d // 6] * roots[n] * roots[n + d]
                rows[0][top - n] = amp
                rows[1][top - n] = amp * (2 * n + d + 1)
                rows[2][top - n] = amp * (2 * n + 1) * (2 * n + 2 * d + 1)
        part = []
        for row in rows:
            prod = Poly(row) * series
            part.append(
                Poly(
                    [
                        prod[top - j] * ((-1) ** j) / fac[j] / fac[d + j]
                        for j in range(top + 1)
                    ]
                )
            )
        part.append(Poly([0, 2]) * part[0].derivative() + Poly([d, -1]) * part[0])
        result.append(part)
    return result


def values(pols, i, j):
    x = h * (i * i + i * j + j * j)
    z = h.sqrt() * acb(R(2 * i + j) / 2, R(3).sqrt() * j / 2)
    phase = z**6
    power = acb(1)
    total = [R(0)] * 4
    for k, part in enumerate(pols):
        r = power.real * (2 if k else 1)
        for a, p in enumerate(part):
            total[a] += r * p(x)
        power *= phase
    return tuple(q * (-x / 2).exp() for q in total)


def tail():
    n = 37
    low = 3 * h * n**2 / 4
    high = 3 * h * n**2
    assert low > degree * 2 and degree == 517
    size = sum(abs(x) for col in pair for x in col)
    assert size < 10
    top = (
        6
        * n
        * 100
        * (1 + 2 * high) ** 2
        * low**degree
        / fac[degree]
        * (-low / 2 + R(degree**2) / low).exp()
    )
    assert (R(2 * degree + 5) / n - 3 * h * (2 * n + 1) / 8).exp() < R(".5")
    assert 2 * top < R("1e-90")
    return R("1e-90")


def certify():
    V = coeff()
    P = square(V)
    Q = polynomials()
    table = {}
    D2 = S2 = defect = Bh = Br = slope = dslope = R(0)
    for ell in range(37):
        for j in range(ell // 2 + 1):
            i = ell - j
            val = values(Q, i, j)
            pts = orbit(i, j)
            for p in pts:
                table[p] = val
            n = len(pts)
            x = h * (i * i + i * j + j * j)
            a, b, c, f = val
            if (i, j) in {(1, 0), (1, 1), (2, 1)}:
                print(i, j, "derivative", f.str(12), flush=True)
            slope += n * f**2
            dslope += n * ((1 + 2 * x) * f) ** 2
            defect += n * abs(a - int(ell == 0))
            D2 += n * ((1 + 2 * x) * (a - int(ell == 0))) ** 2
            Br += n * abs(b - x * a)
            Bh += n * abs(c)
    S2 = (
        table[0, 0][2]
        + 2 * sum(z * table[p][1] for p, z in V.items())
        + sum(z * table[p][0] for p, z in P.items())
    )
    print(
        "norm errors", S2.sqrt().str(14), D2.sqrt().str(14), defect.str(14), flush=True
    )
    print("slopes", slope.sqrt().str(14), dslope.sqrt().str(14))
    print("Bessel bounds", Bh.sqrt().str(14), Br.sqrt().str(14), flush=True)
    print("potential", sum(abs(v) for k, v in V.items() if k != (0, 0)).str(14))
    extra = tail()
    assert R("1.4592174387792") < energy < R("1.4592174387793")
    assert sum(abs(v) for k, v in V.items() if k != (0, 0)) < R("4.16")
    assert 0 < S2 < R("7.2e-12") ** 2 and D2.sqrt() + extra < R("7.8e-10")
    assert defect + extra < R("8e-12") and Bh + extra < 32 and Br + extra < 6
    assert slope.sqrt() < R("1.30") and dslope.sqrt() < 15
    moment = sum(
        abs(c) * (h * (i * i + i * j + j * j)).sqrt() for (i, j), c in V.items()
    )
    assert moment < 10
    for s, bound in enumerate(["1.01", "1.21", "2", "6"]):
        norm2 = sum(
            v**2 * (12 * k + 2 * j + 1) ** s
            for j, col in enumerate(pair)
            for k, v in enumerate(col)
        )
        assert norm2 < R(bound) ** 2
    print("trial moments, slopes and coefficient first moment OK")
    assert S2.sqrt() + (D2.sqrt() + extra + 100 * (defect + extra)) / 2 < R("1e-9")
    wrong = (
        table[0, 0][2]
        + 2 * sum(z * table[p][1] for p, z in V.items())
        + sum(
            a * b * table[i + j, k + ell][0]
            for (i, k), a in V.items()
            for (j, ell), b in V.items()
        )
    )
    assert abs(wrong) > R("7.2e-12") ** 2
    print("tail, residual and Bessel budgets OK; untwisted product fails", wrong.str(9))
    for jump in (R(1) / 10**5, -R(1) / 10**5):
        val = (
            S2
            + 2 * jump * (table[0, 0][1] + sum(c * table[p][0] for p, c in V.items()))
            + jump**2 * table[0, 0][0]
        )
        assert val > R("7.2e-12") ** 2
    print("both shifted energies rejected")
    return S2, D2, defect, Bh, Br


if __name__ == "__main__":
    certify()
