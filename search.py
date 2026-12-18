"""Exploratory floating-point solve; not used for certification."""

import numpy as np
from scipy.special import eval_genlaguerre, gammaln
from scipy.optimize import root


def norm(p):
    a, b = p
    return a * a + a * b + b * b


def reps(k):
    return sorted(
        [(a, b) for a in range(1, k + 1) for b in range(a + 1) if norm((a, b)) <= k],
        key=norm,
    )


def orbit(p):
    pts = set()
    for j, ell in (p, (sum(p), -p[1])):
        for _ in range(6):
            pts.add((j, ell))
            j, ell = -ell, j + ell
    return sorted(pts)


def matrices(n, K, delta, h):
    a = np.arange(n) * 6 + h
    b = np.abs(a[:, None] - a)
    c = np.minimum(a[:, None], a)
    result = []
    for i, j in reps(K):
        x = (2 * np.pi / np.sqrt(3)) * delta * norm((i, j))
        theta = np.angle(i + j * np.exp(1j * np.pi / 3))
        result.append(
            len(orbit((i, j)))
            * np.cos(theta * b)
            * np.exp(0.5 * (gammaln(c + 1) - gammaln(c + b + 1) + b * np.log(x) - x))
            * eval_genlaguerre(c, b, x)
        )
    return np.array(result)


def model(n, K, delta, initial=None):
    m0, m1 = [matrices(n, K, delta, h) for h in range(2)]

    def sector(p, m, h):
        M = np.diag(12 * np.arange(n) + 2 * h + 1) + np.einsum("i,ijk->jk", p, m)
        a, V = np.linalg.eigh(M)
        u = V[:, 0] * np.sign(V[0, 0])
        B = m @ u
        D = (B @ V[:, 1:]) / np.sqrt(a[1:] - a[0])
        return a[0], u, B @ u, -2 * D @ D.T

    def fun(x, report=False):
        p, r = x[:-1], x[-1]
        E, u, A, H = sector(p, m0, 0)
        F, v, B, J = sector(p, m1, 1)
        if report:
            return E, u, v, r, p
        grad = np.r_[(1 - r) * A + r * B, F - E]
        jac = np.block(
            [
                [(1 - r) * H + r * J, (B - A)[:, None]],
                [(B - A)[None, :], np.zeros((1, 1))],
            ]
        )
        return grad, jac

    guess = np.zeros(len(m0) + 1)
    guess[0] = 0.55
    guess[-1] = 0.2
    if initial is not None:
        guess = initial
    fit = root(fun, guess, jac=True, tol=1e-11)
    info = fun(fit.x, True)
    E, u, v, r, p = info
    low = []
    for h in range(6):
        m = matrices(n, K, delta, h)
        M = np.diag(12 * np.arange(n) + 2 * h + 1) + np.einsum("i,ijk->jk", p, m)
        low.append(np.linalg.eigvalsh(M)[:2])
    print(
        "delta",
        delta,
        "N,K",
        n,
        K,
        "E,r",
        E,
        r,
        "err",
        np.linalg.norm(fit.fun),
        "norm",
        sum(abs(x) * len(orbit(z)) for x, z in zip(p, reps(K))),
        "low",
        np.round(np.array(low)[:, 0], 4),
        flush=True,
    )
    return info


if __name__ == "__main__":
    for d in (1, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 2):
        info = model(37, 22, d)
        if d == 1:
            print(info[-1], info[1][::5], info[2][::5])


def trial(n=87, K=91):
    E, u, v, r, V = model(n, K, 1)

    def code(x):
        return [int(round(z * 10**17)) for z in x]

    return dict(
        E=code([E])[0],
        u=code(u * np.sqrt(1 - r)),
        v=code(v * np.sqrt(r)),
        potential=[[j, k, x] for (j, k), x in zip(reps(K), code(V), strict=True)],
    )
