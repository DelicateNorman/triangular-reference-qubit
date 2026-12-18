"""Finite ball data for the two candidate sectors."""

from collections import defaultdict
from math import factorial
from functools import lru_cache
from pathlib import Path
import sys
import json

from flint import arb as R, arb_poly as Poly, ctx

Q = 10**13
scale = 10**16
data = json.loads(Path("data.json").read_text())


def norm(p):
    a, b = p
    return a * a + a * b + b * b


def reps(K):
    return sorted(
        [(i, j) for i in range(1, K + 1) for j in range(i + 1) if norm((i, j)) <= K],
        key=norm,
    )


def orbit(p):
    pts = set()
    for a, b in (p, (sum(p), -p[1])):
        for _ in range(6):
            pts.add((a, b))
            a, b = -b, a + b
    return pts


def angles(i, j, n):
    vals = [1]
    a, b = 1, 0
    for _ in range(1, n):
        for k in range(6):
            a, b = a * i - b * j, a * j + b * (i + j)
        vals.append(2 * a + b)
    return vals


@lru_cache(None)
def geom(n, K, L, prec):
    index = {}
    counts = {}
    for ell in range(L):
        for j in range(ell // 2 + 1):
            p = ell - j, j
            for q in orbit(p):
                assert q not in index
                index[q] = p
            counts[p] = len(orbit(p))
    assert len(index) == 1 + 3 * L * (L - 1)
    by = {p: i for i, q in enumerate(reps(K)) for p in orbit(q)}
    square = defaultdict(int)
    for (a, b), i in by.items():
        for (j, k), m in by.items():
            tgt = index[a + j, b + k]
            square[tgt, min(i, m), max(i, m), abs(a * k - b * j)] += 1
    N = 6 * n - 5
    fac = [factorial(i) for i in range(N + 1)]
    roots = [R(v).sqrt() for v in fac]
    series = Poly([1 / R(v) for v in fac])
    return fac, roots, series, counts, square, {p: angles(*p, n) for p in counts}


def offsets(w, h, fac, roots, series):
    amp = [x * roots[6 * i + h] for i, x in enumerate(w)]
    F = []
    G = []
    for k in range(len(w)):
        d = 6 * k
        top = 6 * (len(w) - 1 - k) + h
        line = [R(0)] * (top + 1)
        other = line.copy()
        for j in range(len(w) - k):
            m = 6 * j + h
            line[top - m] = z = amp[j] * amp[j + k]
            other[top - m] = z * (2 * m + 1 + d)
        for a, ret in ((line, F), (other, G)):
            vals = Poly(a) * series
            ret.append(
                Poly(
                    [
                        (-1) ** i * vals[top - i] / fac[i] / fac[i + d]
                        for i in range(top + 1)
                    ]
                )
            )
    return F, G


def settings(n):
    return {44: (26, 928, 48), 36: (24, 768, 42), 28: (21, 640, 40)}[n]


def evaluate(record, s):
    left, right, n, K, mix, rows = record
    L, prec, nodes = settings(n)
    assert ctx.prec == prec
    t = ((left + right) + s * (right - left)) / (2 * Q)
    fac, roots, series, counts, square, angular = geom(n, K, L, prec)
    v = [R(0)] * len(rows[0])
    for row in reversed(rows):
        v = [a * s + b for a, b in zip(v, row, strict=True)]
    v = [a / scale for a in v]
    cs = v[2 * n : -3]
    ratio, E, F = v[-3:]
    pots = reps(K)
    assert len(cs) == len(pots)
    # Signed Weyl product, before compression.
    theta = t * t * R(3).sqrt() / 2
    ph = {j: (theta * j).cos() for _, _, _, j in square}
    conv = defaultdict(int)
    for (q, k, ell, j), m in square.items():
        conv[q] += m * cs[k] * cs[ell] * ph[j]
    raw = []
    energies = []
    variances = []
    x = {p: t * t * norm(p) for p in counts}
    exp = {p: (-z / 2).exp() for p, z in x.items()}
    factors = [t ** (6 * k) for k in range(n)]
    for h, A in enumerate((E, F)):
        w = v[n * h : n * h + n]
        pol, G = offsets(w, h, fac, roots, series)

        def moments(seq, pairs):
            vals = {}
            cache = {}
            for p in pairs:
                m = norm(p)
                if m not in cache:
                    cache[m] = [f(x[p]) * a * exp[p] for f, a in zip(seq, factors)]
                vals[p] = sum(a * b for a, b in zip(angular[p], cache[m]))
            return vals

        f = moments(pol, counts)
        g = moments(G, pots)
        raw.append(f)
        energies.append(
            sum((12 * i + 2 * h + 1 - A) * u * u for i, u in enumerate(w))
            + sum(counts[p] * c * f[p] for c, p in zip(cs, pots))
        )
        variances.append(
            sum(((12 * i + 2 * h + 1 - A) * u) ** 2 for i, u in enumerate(w))
            + 2 * sum(counts[p] * c * (g[p] - A * f[p]) for c, p in zip(cs, pots))
            + sum(u * f[p] for p, u in conv.items())
        )
    f, g = raw
    d = {p: (1 - ratio) * f[p] + ratio * g[p] - int(p == (0, 0)) for p in counts}
    return [
        *(abs(y) for y in energies),
        *(abs(z).sqrt() for z in variances),
        sum(m * d[p] ** 2 for p, m in counts.items()).abs_upper().sqrt(),
        sum(m * (x[p] * d[p]) ** 2 for p, m in counts.items()).abs_upper().sqrt(),
        sum(m * (x[p] * (f[p] - g[p])) ** 2 for p, m in counts.items())
        .abs_upper()
        .sqrt(),
        *(sum(m * abs(u[p]) for p, m in counts.items()) for u in (f, g)),
        (f[1, 0] - g[1, 0]) * R(6).sqrt(),
    ]


def single(index, k):
    row = data[index]
    L, ctx.prec, N = settings(row[2])
    return evaluate(row, (R.pi() * (2 * k + 1) / (2 * N)).cos())


if __name__ == "__main__":
    for j in map(int, sys.argv[1:]):
        print(j, *(x.str(5) for x in single(j, 0)), flush=True)
