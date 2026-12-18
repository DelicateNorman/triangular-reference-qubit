"""Full-space lower certificates. Run with python-flint 0.9.0, assertions on."""

from flint import arb as R, ctx
from fractions import Fraction as Q
from pathlib import Path
import json

ctx.prec = 768
L = 300
directions = ((1, 0), (1, 1), (2, 0), (2, 1), (3, 0), (2, 2), (3, 1))


def read():
    rows = json.loads(Path("trial.json").read_text())
    a = 10000
    assert rows
    for A, B, U, v, T, c in rows:
        assert all(type(t) is int for t in [A, B, U, T, *v, *c])
        assert a == A < B <= 12000 and len(v) == 84 and len(c) == 8
        assert 0 < U < 230000 and 1000000 < T < 1600000 and c[-1] > 0
        a = B
    assert a == 12000
    return rows


def matrix(B, c):
    # H plus the supporting potential plus the one-photon penalty.
    h = R(2) * R.pi() * B / (10000 * R(3).sqrt())
    blocks = [
        [
            [R(2 * i + 1) if i == j else R(0) for j in range(r, L, 6)]
            for i in range(r, L, 6)
        ]
        for r in range(6)
    ]
    blocks[1][0][0] += R(c[-1]) / 10**8
    roots = [R(i).sqrt() for i in range(L)]
    norm = R(0)
    for (a, b), coef in zip(directions, c[:-1], strict=True):
        d = a * a + a * b + b * b
        scale = R(coef) * (6 if b == 0 or a == b else 12) / 10**8
        norm += abs(scale)
        x = h * d
        assert x < 57
        t = x.sqrt()
        u, v = 1, 0
        weights = []
        for i in range(L):
            if i % 6 == 0:
                weights.append(scale * (2 * u + v) / (2 * d ** (i // 2)))
            u, v = a * u - b * v, b * u + (a + b) * v
        col = [(-x / 2).exp()]
        for j in range(1, L):
            col.append(col[-1] * t / roots[j])
        for j in range(L):
            block = blocks[j % 6]
            k = j // 6
            for i in range(j, L, 6):
                block[i // 6][k] += weights[(i - j) // 6] * col[i]
            if j + 1 < L:
                col = [
                    (roots[i] * z - t * y) / roots[j + 1]
                    for i, (z, y) in enumerate(zip([R(0)] + col, col))
                ]
    assert norm < 14
    return blocks


def positive(block, r, T):
    # Lower triangle only; eliminate highest levels first.
    A = [line[: j + 1] for j, line in enumerate(block)]
    for i, row in enumerate(A):
        row[i] -= R(T) / 10**6 + (1 if 6 * i + r >= 48 else R("1e-7"))
    pivot = R(1000)
    for j in reversed(range(len(A))):
        z = A[j][j]
        if not z > 0:
            return False, j, z
        pivot = pivot.min(z)
        for k in range(j):
            w = A[j][k] / z
            for i in range(k + 1):
                A[k][i] -= w * A[j][i]
    return True, -1, pivot


def tail():
    # Sum of squared entries from levels 0..47 to [300,infty)
    bound = R(48) * R(2) ** (47 - L) * (R(57) + 2 * (R(47 * 57) / 2).sqrt()).exp()
    assert 14**2 * bound < R("1e-10")
    assert 2 * 14**2 < 2 * L + 1 - 14 - 2
    print("weighted low-column tail bound", bound.str(7))


def compare(A, B, U, T, c, pad=Q(3, 10000)):
    t = Q(A, B)
    m = Q(U, 10**6) + pad
    q = t * t * m * m / (2 - m) + t * (1 - t) * m
    return Q(T, 10**6) - 1 - 2 * t * m - Q(c[-1], 10**8) * q


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    tail()
    for A, B, U, _, T, c in read():
        mats = matrix(B, c)
        checks = [positive(m, r, T) for r, m in enumerate(mats)]
        assert all(t[0] for t in checks), checks
        gap = compare(A, B, U, T, c)
        assert gap > Q(1, 4000)
        assert not positive(mats[0], 0, T + 2000)[0]
        assert compare(A, B, U, T, c, Q(1, 50)) < 0
        print(
            "B",
            B,
            "min pivot",
            min(q[2] for q in checks).str(8),
            "slack",
            float(gap),
            flush=True,
        )
