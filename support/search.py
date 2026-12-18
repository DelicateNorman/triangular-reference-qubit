"""Floating discovery for the two possible sector patterns."""

from math import pi
from scipy.special import eval_genlaguerre, gammaln
from scipy.optimize import root
import numpy as np


def reps(K):
    return sorted(
        [
            (i, j)
            for i in range(1, int(np.sqrt(K)) + 1)
            for j in range(i + 1)
            if i * i + i * j + j * j <= K
        ],
        key=norm,
    )


def norm(p):
    a, b = p
    return a * a + a * b + b * b


def mult(p):
    return 6 if p[1] == 0 or p[0] == p[1] else 12


def mat(t, n, K, h, m=None):
    rows = np.arange(m or n) * 6 + h
    cols = np.arange(n) * 6 + h
    d = np.abs(rows[:, None] - cols)
    k = np.minimum(rows[:, None], cols)
    p = reps(K)
    x = np.asarray([t * t * norm(v) for v in p])[:, None, None]
    theta = np.angle(np.array([a + b * np.exp(1j * pi / 3) for a, b in p]))[
        :, None, None
    ]
    # Generalized Laguerre in the radial matrix elements.
    y = np.exp((gammaln(k + 1) - gammaln(k + d + 1) + d * np.log(x) - x) / 2)
    return (
        np.array([mult(v) for v in p])[:, None, None]
        * np.cos(theta * d)
        * y
        * eval_genlaguerre(k, d, x)
    )


def solve(t, n, K, mix):
    mats = [mat(t, n, K, i) for i in [0, 1]]

    def sector(c, i):
        m = mats[i]
        M = np.diag(12 * np.arange(n) + 2 * i + 1) + np.einsum("i,ijk->jk", c, m)
        a, V = np.linalg.eigh(M)
        u = V[:, 0] * np.sign(V[0, 0])
        B = m @ u
        D = (B @ V[:, 1:]) / np.sqrt(a[1:] - a[0])
        return a[0], u, B @ u, -2 * D @ D.T

    def fun(x):
        if not mix:
            return sector(x, 0)[2:]
        E, u, A, H = sector(x[:-1], 0)
        F, v, B, J = sector(x[:-1], 1)
        r = x[-1]
        return np.r_[(1 - r) * A + r * B, F - E], np.block(
            [
                [(1 - r) * H + r * J, (B - A)[:, None]],
                [(B - A)[None, :], np.zeros((1, 1))],
            ]
        )

    x = np.zeros(len(mats[0]) + mix)
    x[0] = 0.5
    if mix:
        x[-1] = 0.12
    fit = root(fun, x, jac=True, tol=1e-11)
    if np.linalg.norm(fit.fun) > 1e-8:
        raise ValueError("fit failure")
    c = fit.x[:-1] if mix else fit.x
    r = fit.x[-1] if mix else 0
    E, u = sector(c, 0)[:2]
    F, v = sector(c, 1)[:2]
    return u, v, c, r, E, F


def diagnostic(delta, n, K, mix):
    t = np.sqrt(2 * pi * delta / np.sqrt(3))
    u, v, c, r, E, F = solve(t, n, K, mix)
    g = []
    sig = []
    res = []
    Mp = np.array([mult(p) for p in reps(K)])
    for i, w in enumerate((u, v)):
        a = mat(t, n, K, i, n + 20)
        high = np.einsum("i,ijk,k->j", c, a[:, n:, :], w)
        res.append(np.linalg.norm(high))
        Bp = reps(120)
        f = np.array([w @ b @ w for b in mat(t, n, 120, i)]) / np.sqrt(
            [mult(p) for p in Bp]
        )
        g.append(f)
        sig.append(np.sum(np.array([mult(p) for p in Bp]) ** 0.5 * abs(f)))
    M = np.array([norm(p) for p in Bp]) * t * t
    err = (1 - r) * g[0] + r * g[1]
    print(
        delta,
        "r,F-E",
        np.round([r, F - E], 8),
        "T",
        round(abs(c) @ Mp, 5),
        "eig",
        np.array(res),
        "moments",
        np.array([np.linalg.norm(err), np.linalg.norm(M * err)]),
        "sep",
        round(abs(g[0][0] - g[1][0]), 3),
        "sums",
        np.round(sig, 2),
        "weighted diff",
        round(np.linalg.norm((g[0] - g[1]) * M), 2),
        flush=True,
    )


if __name__ == "__main__":
    for d in [1, 1.05, 1.12, 1.2, 1.2537, 1.26, 1.35, 1.5, 1.65, 1.864]:
        diagnostic(d, 47, 43, d <= 1.2537)
