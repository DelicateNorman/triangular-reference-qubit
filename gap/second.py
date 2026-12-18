"""Independent radial Laguerre recurrence and low-first Cholesky."""

from flint import arb as R, ctx
import json
from pathlib import Path
from math import factorial

ctx.prec = 960
L = 300
fac = [R(factorial(j)).sqrt() for j in range(L)]


def certify(B, T, coefs):
    # Build extreme offsets first, summing all points for each norm explicitly.
    norms = sorted(
        {
            i * i + i * j + j * j
            for i in range(-5, 6)
            for j in range(-5, 6)
            if 0 < i * i + i * j + j * j <= 13
        }
    )
    assert norms == [1, 3, 4, 7, 9, 12, 13]
    mats = [[[R(0) for _ in range(50)] for _ in range(50)] for _ in range(6)]
    for j in range(L):
        mats[j % 6][j // 6][j // 6] = (
            2 * j + 1 - R(T) / 10**6 - (1 if j >= 48 else R("1e-7"))
        )
    mats[1][0][0] += R(coefs[7]) / 10**8
    for norm, c in zip(norms, coefs):
        pts = [
            (i, j)
            for i in range(-5, 6)
            for j in range(-5, 6)
            if i * i + i * j + j * j == norm
        ]
        x = 2 * R.pi() * B * norm / (R(3).sqrt() * 10000)
        arg = [R.atan2(R(3).sqrt() * j, 2 * i + j) for i, j in pts]
        for d in range(0, L, 6):
            factor = (
                R(c)
                / 10**8
                * sum((d * t).cos() for t in arg)
                * x ** (d // 2)
                * (-x / 2).exp()
            )
            a, b = R(0), R(1)
            for j in range(L - d):
                mats[j % 6][(j + d) // 6][j // 6] += factor * b * fac[j] / fac[j + d]
                a, b = b, ((2 * j + 1 + d - x) * b - (j + d) * a) / (j + 1)
    for mat in mats:
        for j in range(50):
            for k in range(j + 1):
                y = mat[j][k] - sum(mat[j][r] * mat[k][r] for r in range(k))
                if j == k:
                    assert y > 0
                    mat[j][k] = y.sqrt()
                else:
                    mat[j][k] = y / mat[k][k]
    print(B, "six Cholesky factors verified", flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    for A, B, U, v, T, c in json.loads(Path("trial.json").read_text()):
        certify(B, T, c)
