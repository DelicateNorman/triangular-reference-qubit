"""Exploratory Chebyshev fits; no floating estimates used by checkers."""

import json
import contextlib
import io
import numpy as np

from search import model

if __name__ == "__main__":
    out = []
    X = np.cos(np.pi * (np.arange(10) + 0.5) / 10)
    for i in range(8):
        mat = []
        for x in X:
            t = 1 + 0.006 * (2 * i + 1 + x)
            with contextlib.redirect_stdout(io.StringIO()):
                E, u, v, r, p = model(34, 31, t * t)
            assert 0 < r < 1
            mat.append(np.r_[np.sqrt(1 - r) * u, np.sqrt(r) * v])
        P = np.polynomial.chebyshev.chebfit(X, np.array(mat), 9)
        out.append(
            [
                [int(round(z * 10**16)) for z in row]
                for row in np.linalg.solve(
                    np.polynomial.polynomial.polyvander(X, 9), np.array(mat)
                )
            ]
        )
        print("strip", i, "energy", E, "last term", np.max(abs(P[-1])), flush=True)
    with open("columns.json", "w") as f:
        json.dump(out, f, indent=1)
