"""Import the earlier proof's Weyl polynomial and signed product calculations."""

import sys
from contextlib import chdir
import json
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "support"))
with chdir(Path(__file__).resolve().parents[1] / "support"):
    import nodes

trial = json.loads(Path("trial.json").read_text())
assert trial[:5] == [21324000000000, 21465000000000, 68, 67, False]
assert len(trial[5]) == 13
assert all(
    len(row) == 139 + len(nodes.reps(67))
    and all(type(t) is int for t in row)
    and row[-3] == 0
    for row in trial[-1]
)
nodes.scale = 10**18
L = 28
PREC = 1664
M = 40
nodes.settings = lambda n: (L, PREC, M)
nodes.data = [trial]
