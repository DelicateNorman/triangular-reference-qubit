"""Produce the supplementary finite trial at a rational displacement length."""

import json
from pathlib import Path
from common import nodes as nodes  # initialize the support module path
from search import solve

if __name__ == "__main__":
    p = 21325856593343
    u, v, c, r, E, F = solve(p / 10**13, 110, 112, False)
    row = [int(round(y * 10**21)) for y in [*u, *v, *c, r, E, F]]
    Path("generated-point.json").write_text(
        json.dumps([p, p, 110, 112, False, [row]]) + "\n"
    )
    print(E, F, F - E, len(row))
