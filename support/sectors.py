"""Small operator blocks and nearest-orbit moments, independent of the node scan."""

from math import factorial
from cover import read, abs_sum, R, ctx, orbit, norm, data

ctx.prec = 256


def radial(t, levels):
    # Matrix on the specified levels via the three-term Laguerre formula.
    end = max(levels)
    need = {
        d: {min(i, j) for i in levels for j in levels if abs(i - j) == d}
        for d in {abs(i - j) for i in levels for j in levels}
    }
    vals = {}
    x = t * t
    g = (-x / 2).exp()
    for d, row in need.items():
        a, b = R(0), R(1)
        f = g * t**d
        for n in range(end - d + 1):
            if n in row:
                y = f * (R(factorial(n)) / factorial(n + d)).sqrt() * b
                vals[n + d, n] = y
                vals[n, n + d] = (-1) ** d * y
            a, b = b, ((2 * n + 1 + d - x) * b - (n + d) * a) / (n + 1)
    return vals


def degrees(coeff):
    return sum(len(orbit(p)) * abs_sum(z.derivative()) for p, z in coeff.items())


def sector(i):
    t, u, v, c, r, E, F = read(i)
    levels = list(range(2, 6)) + list(range(8, 12)) + list(range(14, 18))
    vbound = sum(len(orbit(p)) * abs_sum(z) * R(norm(p)).sqrt() for p, z in c.items())
    slope = abs_sum(E.derivative()) + degrees(c) + t[1] * 2 * R(18).sqrt() * vbound
    m = 6
    for ell in range(m):
        s = R(2 * ell + 1 - m) / m
        blocks = {p: radial(t(s) * R(norm(p)).sqrt(), levels) for p in c}
        angles = {p: R.atan2(R(3).sqrt() * p[1], 2 * p[0] + p[1]) for p in c}
        for j in range(2, 6):
            M = []
            for x in (j, j + 6, j + 12):
                line = []
                for y in (j, j + 6, j + 12):
                    w = sum(
                        len(orbit(p))
                        * coef(s)
                        * blocks[p][x, y]
                        * ((x - y) * angles[p]).cos()
                        for p, coef in c.items()
                    )
                    if x == y:
                        w += R(".9") * (2 * x + 1) - E(s) - 2 - slope / m
                    line.append(w)
                M.append(line)
            for x in range(3):
                assert M[x][x] > 0, (i, j, ell, M)
                for y in range(x + 1, 3):
                    for z in range(x + 1, 3):
                        M[y][z] -= M[y][x] * M[x][z] / M[x][x]
    return slope / m


def nearest(i):
    t, u, v, c, r, E, F = read(i)
    du = max(sum(abs_sum(p.derivative()) ** 2 for p in col).sqrt() for col in (u, v))
    tail = max(sum(abs_sum(p) ** 2 for p in col[10:]).sqrt() for col in (u, v))
    for col in (u, v):
        assert (
            sum((2 * (6 * k + 1) + 1) * abs_sum(y) ** 2 for k, y in enumerate(col)) < 4
        )
    m = 20
    err = (2.01 * du + R("2.84") * t[1]) / m + R("2.01") * tail + R("1e-8")
    diff = cross = R(2)
    for j in range(m):
        s = R(2 * j + 1 - m) / m
        cols = [
            {6 * k + h: p(s) for k, p in enumerate(col[:10])}
            for h, col in enumerate((u, v))
        ]
        mat = radial(t(s), sorted([*cols[0], *cols[1]]))

        def w(x, y):
            return sum(a * b * mat[p, q] for p, a in x.items() for q, b in y.items())

        A, B = cols
        diff = diff.min((w(A, A) - w(B, B) - 2 * err) * R(6).sqrt())
        cross = cross.min(-w(A, B) - err)
    assert diff > R(".45") and cross > R(".075")
    assert diff > 1 or (F - E)(-1) > R(".2")
    return diff, cross


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    for i in range(len(data)):
        print(i, *(x.str(6) for x in (sector(i), *nearest(i))), flush=True)
