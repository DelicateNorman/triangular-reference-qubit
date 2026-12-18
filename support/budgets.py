"""Scalar bounds for the normalized trials and the boundary contradiction."""

from fractions import Fraction as Q
from cover import R, read, data, low, abs_sum
from nodes import orbit


def ranks():
    for d, j in [("1.2535", 7), ("1.27", 8)]:
        x = (2 * R.pi() * R(d) / R(3).sqrt()).sqrt()
        for i in range(len(data)):
            t, u, v, c, r, E, F = read(i)
            if i == j:
                s = (x - t[0]) / t[1]
                assert abs(s) < 1
                print(
                    "delta",
                    d,
                    "parameter",
                    s.str(9),
                    "test",
                    (r(s) if i == 7 else (F - E)(s)).str(9),
                )
            else:
                s = 1 if i < j else -1
            if i <= j == 7:
                assert data[i][4] and low(-r.derivative()) > 0 and r(s) > R(".00021")
            if i >= j == 8:
                assert (
                    not data[i][4]
                    and low((F - E).derivative()) > 0
                    and (F - E)(s) > R(".13")
                )
            if j == 7:
                assert sum(len(orbit(p)) * abs_sum(y) for p, y in c.items()) + abs_sum(
                    E
                ) < R("8.3")


def form():
    assert R("1.904") ** 2 < 2 * R.pi() / R(3).sqrt() and R("2.6") ** 2 < R("6.761")
    assert 1 + 6 * R("-1.8").exp() + 18 * R("-5.4").exp() < R("2.1")
    assert 1 / R(16) + 6 / R("7.6") ** 2 + R("1.5") / R("2.7") ** 2 < R(".65") ** 2
    # For n >= 6 these ratios decrease by direct polynomial comparison.
    for n in (0, 1, 6):
        q = Q(21, 30) * (n * n + 9 * n + 17)
        f = n * (n + 4) + (n + 1) * (n + 6)
        if n == 6:
            assert q < Q(".45") * 169 and f < Q(".86") * 169
        else:
            assert max(q, f) < 20
    assert Q(".45") + Q(".4") / Q("12.6") ** 2 < Q(".8") ** 2
    assert Q(".86") + Q(".4") / Q("12.6") ** 2 < 1


def normalize():
    a = Q("1e-10")
    weight = 7 * 25**2
    amp = Q("1e-9")
    shift = Q("2e-12")
    ext = Q("1e-11")
    assert (4 * Q("2e-10") + ext) / (1 - a) + shift < Q("1e-9")
    assert (4 * Q("4e-6") + Q("1e-8")) / (1 - a) + shift < Q("2e-5")
    assert (Q("1.934") / Q("1.904")) ** 2 < Q("1.04")
    corr = (24 + Q("1e-8") + ext) * a / (1 - a)
    assert 24 + Q("1e-8") + ext + corr < 25
    assert 4 * Q("2e-7") + amp + ext + corr < Q("1e-6")
    assert 45 * (4 * Q("2e-7") + amp) + ext + corr < Q(".0001")
    assert Q("1.04") * 4 * Q(".00005") + Q("1e-6") + ext + weight * corr < Q(".00025")
    assert Q("1.04") * 4 * 9 + 2 * (weight * (Q("1e-8") + corr) + ext) < 40
    print("normalization, weighted transfer and tail budgets verified")


def proof():
    R = Q(".025")
    z = Q(".00033")
    ell = Q(".000095")
    j = Q(".028")
    d = Q(".00020")
    g = Q("12.6")
    err = Q("2e-5")
    mu = Q("1e-9")
    eps = Q("2.6e-8")
    assert Q(".99") ** 2 * 12 + 1 > g
    assert 1 - Q("8.3") / g - Q(".65") * R * (Q(".5") + Q("4.5") / g) - eps / g > Q(
        ".32"
    )
    assert Q(".1") > Q(".65") * R * Q("1.4") + eps / 5
    assert 2 * (Q(".9") * 41 - Q("8.3")) > 49
    assert mu + err**2 / (Q(".30") * g) < Q("1.2e-9")
    assert Q(".30") * z * z - 2 * err * z / Q("3.5") - mu > eps
    assert eps + mu + (err / Q("3.5")) ** 2 / Q(".30") < Q("3e-8")
    assert z / Q("3.5") < ell
    assert Q("2.45") * (Q("2.2e-6") + 2 * ell + 2 * ell * ell) < Q(".0005")
    assert Q(".0001") + 50 * Q(".0005") + 25 * ell * ell < 1 - Q(".98") ** 2
    assert Q("2.2e-6") + Q("2.04") * ell + Q("3.25") * z * z + 5 * ell * ell < d
    assert Q(".00025") + 40 * (d + ell * ell) < Q(".00826")
    assert 13 * ell + err + R * (Q("1.02") + Q(".8") * j) < j
    lo = R * (Q(".98") - Q(".8") * j) ** 2
    assert Q(".00826") + Q("1.02") * (err + eps) + 5 * Q("3e-8") < Q(".00829")
    hi = Q(".00829") + 22 * z + Q(".65") * j * j + Q("17.136") * ell + Q("6.72") * j * ell
    assert lo > Q(".022") > Q(".018") > hi
    ang = (err + 5 * R) / (Q(".32") * g)
    assert Q(".999") ** 2 * (1 + ang * ang) < 1
    assert (
        ang < Q(".032")
        and 4 * Q(".032") * Q("2.45") < Q(".45")
        and 2 * Q(".032") < Q(".075")
    )
    assert Q(".999") * (Q(".13") - eps) > err + 5 * R
    print("incompatible boundary estimates", lo, hi, float(lo), float(hi))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    ranks()
    form()
    normalize()
    proof()
