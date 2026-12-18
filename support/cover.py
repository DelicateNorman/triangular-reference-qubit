"""Geometric and polynomial bounds between the node checks."""

from math import factorial
from nodes import R, Poly, ctx, Q, scale, data, settings, reps, orbit, norm
from functools import lru_cache

ctx.prec = 192


def abs_sum(p):
    return sum((abs(v) for v in p.coeffs()), R(0))


def low(p):
    return p[0] - abs_sum(p - p[0])


def majorant(p):
    return Poly([abs(v) for v in p.coeffs()])(Poly([1, 1]))


@lru_cache(None)
def lebesgue(N):
    a = R.pi() / N
    pairs = [
        ((a * (R(i) + R(".5"))).cos(), (a * (R(i) + R(".5"))).sin()) for i in range(N)
    ]
    m = 4096
    step = R.pi() / m
    extra = step / 2 * R(2 * sum(k * k for k in range(N))).sqrt()
    mx = R(0)
    for i in range(m):
        t = (R(i) + R(".5")) * step
        x = t.cos()
        mx = mx.max(
            extra + abs((t * N).cos()) / N * sum(y / abs(x - z) for z, y in pairs)
        )
    print("Lebesgue", N, mx.str(7))
    assert mx < 4


def read(i):
    a, b, n, K, mix, w = data[i]
    assert all(type(z) is int for z in [a, b, n, K]) and isinstance(mix, bool)
    ps = reps(K)
    assert len(w) == 13 and all(
        len(v) == 2 * n + len(ps) + 3 and all(type(z) is int for z in v) for v in w
    )
    assert 1904 * Q // 1000 <= a < b <= 26 * Q // 10 and b - a <= 3 * Q // 100
    assert n in (44, 36, 28) and 0 < K <= 43
    v = [Poly([R(y) / scale for y in x]) for x in zip(*w)]
    return (
        Poly([R(a + b) / (2 * Q), R(b - a) / (2 * Q)]),
        v[:n],
        v[n : 2 * n],
        dict(zip(ps, v[2 * n : -3], strict=True)),
        *v[-3:],
    )


def geometry(i):
    t, u, v, c, r, E, F = read(i)
    if data[i][4]:
        assert abs_sum(F - E) < R("2e-12") and low(-r.derivative()) > 0
        assert r(1) >= 0 and r(-1) < R(".2")
    else:
        assert abs_sum(r) == 0 and low((F - E).derivative()) > 0
        assert (F - E)(-1) >= 0
    assert low(E) > 1 and abs_sum(E) < R("1.5")
    bound = sum(len(orbit(p)) * abs_sum(z) for p, z in c.items())
    assert bound < 7 and bound + abs_sum(F) < R("8.3")

    def B(n):
        return R(n * n + 9 * n + 17) / 3

    for j, col in enumerate((u, v)):
        levels = [(6 * m + j, abs_sum(y)) for m, y in enumerate(col)]
        assert sum(y for n, y in levels) < 2
        assert low(col[0]) > R(".9902")
        assert abs_sum(sum(y * y for y in col) - 1) < R("1e-10")
        assert sum((2 * n + 1) ** 2 * y * y for n, y in levels) < R("3.99") ** 2
        assert (
            R("2.1")
            * sum((n * B(n - 1) + (n + 1) * B(n + 1)) * y * y for n, y in levels)
            < R("10.5") ** 2
        )
    return t, u, v, c, r, E, F


def check(i):
    t, u, v, c, r, E, F = geometry(i)
    L, prec, N = settings(len(u))
    lebesgue(N)
    P = 6 * len(u) - 5
    q = R("2.7") * L**2
    tail = 12 * L * 4 * (1 + 7 * L**2) * (-q / 2 + P**2 / q).exp() * q**P / factorial(P)
    assert q > 2 * P and tail < R("1e-11")
    assert ((2 * P + 3) / R(L) - R("2.7") * (2 * L + 1) / 2).exp() < R(".5")

    def J(z):
        b = 2 * R(P + N).sqrt() * z * t[1]
        return Poly([b**k / factorial(k) for k in range(N + 1)])

    H = J(L - 1)
    V = sum(len(orbit(p)) * majorant(y) * J(R(norm(p)).sqrt()) for p, y in c.items())
    U = [sum(majorant(y) for y in col) for col in (u, v)]
    err = R(2) ** (1 - N)
    cnt = 1 + 3 * (L - 1) * L
    assert cnt <= 2000
    f = [H * z * z for z in U]
    pure = [err * z[N] * cnt for z in f]
    mixed = err * (majorant(1 - r) * f[0] + majorant(r) * f[1])[N] * R(cnt).sqrt()
    eig = []
    ray = []
    for j, z in enumerate(U):
        eig.append(err * (V * z)[N])
        # Include the energy-polynomial term in the Rayleigh residual.
        ray.append(err * (z * z * (V + majorant((E, F)[j])))[N])
    vals = [max(pure), mixed * 7 * (L - 1) ** 2, max(eig), max(ray)]
    print(i, *[x.str(4, radius=False) for x in vals])
    assert max(pure) < R("1e-8") and mixed < R("1e-9")
    assert vals[1] < R("1e-6") and vals[2] < R("1e-8") and vals[3] < R("1e-11")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    assert data[0][0] == 19040000000000 and data[-1][1] == 26000000000000
    assert all(u[1] == v[0] for u, v in zip(data, data[1:]))
    for i in range(len(data)):
        check(i)
