"""From 40 finite nodes to a single uniform trial and its t derivatives."""

from common import nodes as nodes, trial, M, L
from nodes import R, Poly, ctx, orbit, reps, scale, norm
from math import factorial
from cover import lebesgue, abs_sum as S, low, majorant

ctx.prec = 256
# cover imports the node module through the support directory.
T = Poly([R("2.13945"), R(".00705")])
p = [Poly([R(y) / scale for y in col]) for col in zip(*trial[-1])]
u, v = p[:68], p[68:136]
pot = dict(zip(reps(67), p[136:-3], strict=True))
E, F = p[-2:]
diff = F - E


def deriv(y):
    return y.derivative() * (1 / T[1])


def check():
    lebesgue(M)

    def B(j):
        return R(j * j + 9 * j + 17) / 3

    for j, col in enumerate((u, v)):
        w = [(6 * i + j, S(z)) for i, z in enumerate(col)]
        assert S(sum(z * z for z in col) - 1) < R("1e-10")
        assert low(col[0]) > R(".99")
        assert sum(a for m, a in w) < 2
        for level, cap in [(1, "2"), (2, "4" if j else "2.2")]:
            assert sum(a * a * (2 * m + 1) ** level for m, a in w) < R(cap) ** 2
        assert (
            sum((12 * i + 2 * j + 1) ** 2 * S(deriv(z)) ** 2 for i, z in enumerate(col))
            < R(14 if j else 8) ** 2
        )
        assert sum(S(deriv(z)) ** 2 for z in col) < 1
        if j == 0:
            assert R("2.1") * sum(B(m) * (2 * m + 1) ** 2 * a * a for m, a in w) < 23**2
            assert (
                R("2.1")
                * sum((m * B(m - 1) + (m + 1) * B(m + 1)) * a * a for m, a in w)
                < 7**2
            )
    for d, cap in [(False, 3), (True, 8)]:
        w = [(len(orbit(r)), S(deriv(y)) if d else S(y)) for r, y in pot.items()]
        size = S(deriv(E)) if d else S(E)
        assert size**2 + sum(a * a * m for m, a in w) < cap**2
        if not d:
            assert sum(a * m for m, a in w) < 7 and size < R("1.3")
    print("slope bounds", low(deriv(diff)).str(8), S(deriv(diff)).str(8))
    assert low(deriv(diff)) > 8 and S(deriv(diff)) < 11
    assert S(diff) < R(".14")
    assert T[0] - T[1] > R("2.1323") and T[0] + T[1] < R("2.1466")
    print("geometry verified")


def extension():
    P = 403
    Z = R("3.4") * L * L
    x = 5 * L * L
    tail = 12 * L * 4 * (1 + x) * Z**P / factorial(P) * (-Z / 2 + P * P / Z).exp()
    assert R("2.1324") ** 2 * 3 / 4 > R("3.4")
    assert Z > 2 * P and tail < R("1e-35")
    assert ((2 * P + 3) / R(L) - R("3.4") * (2 * L + 1) / 2).exp() < R(".5")

    def J(a):
        h = 2 * R(P + M + 1).sqrt() * a * T[1]
        return Poly([h**k / factorial(k) for k in range(M + 2)])

    V = sum(len(orbit(r)) * majorant(z) * J(R(norm(r)).sqrt()) for r, z in pot.items())
    trial_bounds = []
    factor = R(2) ** (1 - M)
    for col in (u, v):
        U = sum(majorant(z) for z in col)
        for kind, Y in [
            ("eig", V * U),
            ("moment", J(L - 1) * U * U * (1 + 3 * L * (L - 1))),
        ]:
            y = factor * Y[M]
            dy = factor * (M * M * Y[M] + Y[M + 1]) / T[1]
            print(kind, y.str(7), dy.str(7))
            trial_bounds.append((kind, y, dy))
    print("tail", tail.str(8))
    for kind, y, dy in trial_bounds:
        assert y < R("1e-17") and dy < R("1e-12")
    tail2 = (
        12
        * L
        * 10**4
        * (1 + x)
        * Z ** (P + 1)
        / factorial(P + 1)
        * (-Z / 2 + (P + 1) ** 2 / Z).exp()
    )
    assert tail2 < R("1e-32")
    assert ((2 * P + 5) / R(L) - R("3.4") * (2 * L + 1) / 2).exp() < R(".5")
    # Node bounds followed by interpolation and Markov.
    # Continuation of the individual sector-one Gram bound, over a half-step.
    size = 1 + 3 * L * (L - 1)
    radial = R(".65") * 3 * 16 / T(-1)
    assert (
        5 + R(size).sqrt() * (radial + R("4.6")) * R.pi() * T[1] / (2 * M) + tail
        < R("2.3") ** 2
    )
    mult = (T(1) / T(-1)) ** 2
    assert mult < R("1.014")
    deriv_factor = 4 * (M - 1) ** 2 / T[1]
    assert deriv_factor * R("1e-9") + R("1e-12") < R(".0009")
    assert deriv_factor * R("2e-11") + R("2e-12") < R(".000018")
    assert R("1e-14") + 4 * R("1.014") * R("5e-9") < R("2.1e-8")
    for d in ["1.2535", "1.27"]:
        r = (2 * R.pi() * R(d) / R(3).sqrt()).sqrt()
        assert T(-1) < r < T(1)
    for d, sgn in [("1.2535", -1), ("1.27", 1)]:
        x = (2 * R.pi() * R(d) / R(3).sqrt()).sqrt()
        assert sgn * diff((x - T[0]) / T[1]) > R(".001")
    return trial_bounds


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    check()
    extension()
