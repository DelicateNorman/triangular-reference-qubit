"""Produce a single pure-branch polynomial trial. Not required for the proof."""

import sys
import json
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "support"))
from search import solve

if __name__ == "__main__":
    x = np.cos((np.arange(13) + 0.5) * np.pi / 13)
    v = []
    for s in x:
        u, w, c, r, E, F = solve(2.13945 + 0.00705 * s, 68, 67, False)
        v.append(np.r_[u, w, c, r, E, F])
        print(s, E, F, F - E, flush=True)
    coef = np.linalg.solve(np.polynomial.polynomial.polyvander(x, 12), np.array(v))
    rows = [[int(round(a * 10**18)) for a in line] for line in coef]
    Path("generated.json").write_text(
        json.dumps([21324000000000, 21465000000000, 68, 67, False, rows]) + "\n"
    )
