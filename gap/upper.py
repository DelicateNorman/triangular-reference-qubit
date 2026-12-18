"""Check the two-column trial overlaps and weighted correction bound."""

from math import factorial
from flint import arb as R, arb_poly as Poly, ctx
from lower import read

ctx.prec = 1024
N = 247
fac = [factorial(j) for j in range(N + 1)]
roots = [R(x).sqrt() for x in fac]
inv = Poly([1 / R(v) for v in fac])


def polys(coeff, count=42):
    out = []
    for k in range(count):
        d = 6 * k
        top = N - d
        a = [R(0)] * (top + 1)
        for r in (0, 1):
            for i in range(count - k):
                n = 6 * i + r
                a[top - n] = (
                    coeff[count * r + i]
                    * coeff[count * r + i + k]
                    * roots[n]
                    * roots[n + d]
                )
        b = Poly(a) * inv
        out.append(
            Poly(
                [b[top - j] * ((-1) ** j) / fac[j] / fac[d + j] for j in range(top + 1)]
            )
        )
    return out


def tail():
    L = 25
    q = R("2.7") * L**2
    bound = 12 * L * 4 * (1 + 3 * L) * q**N / fac[N] * (-q / 2 + N * N / q).exp()
    assert q > 2 * N and bound < R("1e-22")
    assert ((2 * N + 2) / R(L) - R("2.7") * (2 * L + 1) / 2).exp() < R(".5")
    print("upper weighted tail", bound.str(6))


def moments(h, C, count=42, L=25):
    assert sum(abs(x) for x in C) < 2
    E = sum((6 * (j % count) + j // count) * x * x for j, x in enumerate(C))
    P = polys(C, count)
    t = sum(x * x for x in C)
    coef = [h ** (3 * k) for k in range(count)]
    err = abs(t - 1) + R("1e-22")
    wt = R("1e-22")
    samples = []
    for ell in range(1, L):
        for j in range(ell // 2 + 1):
            i = ell - j
            x = h * (i * i + i * j + j * j)
            u, b = 1, 0
            s = P[0](x)
            for n in range(1, 6 * count):
                u, b = i * u - j * b, j * u + (i + j) * b
                if n % 6 == 0:
                    s += (2 * u + b) * P[n // 6](x) * coef[n // 6]
            amp = s * (-x / 2).exp()
            m = 6 if j == 0 or j == i else 12
            err += m * abs(amp)
            wt += m * x.sqrt() * abs(amp)
            if (i, j) in [(1, 0), (1, 1), (3, 2), (6, 0)]:
                samples.append(amp)
    return E, t, err, wt, samples


def repaired(E, t, e, w):
    assert e < R(".01")
    return ((E / (1 - e)).sqrt() + t.sqrt() * w / (2 * (1 - e) ** R("1.5"))) ** 2


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    tail()
    for A, B, U, v, T, c in read():
        E, t, e, w, _ = moments(
            R(2) * R.pi() * A / (10000 * R(3).sqrt()), [R(i) / 10**14 for i in v]
        )
        result = repaired(E, t, e, w)
        assert result < R(U) / 10**6 and E > R(U - 100) / 10**6
        print(
            "A",
            A,
            "error",
            e.str(4),
            "moment",
            w.str(4),
            "cost bound",
            result.str(11),
            flush=True,
        )
