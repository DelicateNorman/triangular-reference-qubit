"""Numerical trial choice, not part of proof."""

import json
import numpy as np
from scipy.optimize import root

from search import matrices, model


def pen(d, q, n=30, K=7):
    mats = [matrices(n, K, d, h) for h in [0, 1]]

    def sol(x, ret=False):
        c = x[:-1]
        r = x[-1]
        g = []
        for h, m in enumerate(mats):
            M = np.diag(12 * np.arange(n) + 1 + 2 * h) + np.einsum(
                "i,ijk->jk", c[:-1], m
            )
            M[0, 0] += h * c[-1]
            a, V = np.linalg.eigh(M)
            u = V[:, 0] * np.sign(V[0, 0])
            B = np.vstack([m @ u, h * V[0, 0] * np.sign(V[0, 0]) * np.eye(n)[0]])
            D = (B @ V[:, 1:]) / np.sqrt(a[1:] - a[0])
            g.append((a[0], B @ u, -2 * D @ D.T))
        (E, A, H), (F, B, J) = g
        if ret:
            return E, F, r
        R = (1 - r) * A + r * B
        R[-1] -= q
        return np.r_[R, F - E], np.block(
            [
                [(1 - r) * H + r * J, (B - A)[:, None]],
                [(B - A)[None, :], np.zeros((1, 1))],
            ]
        )

    x = np.zeros(len(mats[0]) + 2)
    x[0] = 0.7
    x[-2] = 1.5
    x[-1] = q
    fit = root(sol, x, jac=True, tol=1e-11)
    E, F, r = sol(fit.x, True)

    assert np.linalg.norm(fit.fun) < 1e-9
    return fit.x[:-1], min(E, F)


def row(A, B):
    a, b = A / 10000, B / 10000
    E, u, v, r, c = model(42, 31, a)
    mag = 10**14
    U = int(
        np.ceil(
            (r + (np.arange(42) * 6) @ (u * u * (1 - r) + v * v * r) + 0.00006) * 10**6
        )
    )
    cap = U / 1e6 + 0.0001
    q = cap**2 / (2 - cap) + (1 - a / b) * cap
    p, low = pen(b, q, 44, 13)
    T = int(np.floor((low - 0.00045) * 10**6))
    entry = [
        A,
        B,
        U,
        [int(round(t * mag)) for t in np.r_[np.sqrt(1 - r) * u, np.sqrt(r) * v]],
        T,
        [int(round(t * 10**8)) for t in p],
    ]
    print(
        "test",
        A,
        B,
        "slack",
        round(T / 1e6 - 1 - 2 * a * cap / b - p[-1] * q, 6),
        "U",
        U,
        "q",
        q,
        "E",
        T,
        flush=True,
    )
    return entry


if __name__ == "__main__":
    nodes = [10000, 11000, 11500, 11750, 11900, 11975, 12000]
    data = [row(a, b) for a, b in zip(nodes, nodes[1:])]
    with open("trial.json", "w") as f:
        json.dump(data, f, indent=1)
