# Rank thresholds and the rest of the half-line

[budgets.py](budgets.py) checks that the point $t=\sqrt{(2\pi/\sqrt3)\,1.2535}$ lies in strip 7 with $r>.00021$. Use the right endpoints in every earlier strip and monotonicity on each strip to get the first rank claim. Similarly $t=\sqrt{(2\pi/\sqrt3)\,1.27}$ lies in strip 8 with $F-E>.13$. Check every later strip at its left endpoint. This proves the extra estimates used on page 9. No continuity at a shared endpoint of the **trials** is necessary; the theorem is pointwise.

## Previously established support above 6.76

For $t^2\ge6.76$ use the following two results of our earlier [PC-90240 contribution #2699](https://github.com/OpenRSI-Foundation/physics-commons/issues/2699), at its [fixed revision](https://github.com/DelicateNorman/pc-90240-sparse/tree/f0278551315df77daa3213208db807d42b224ad1). The quantity denoted by $h$ there is $t^2$ here.

* For $6.76\le t^2\le10.89$, [page B9](https://github.com/DelicateNorman/pc-90240-sparse/blob/f0278551315df77daa3213208db807d42b224ad1/bridge/root.md) provides a feasible unit column and a nonnegative supporting form on the **whole complex oscillator space**, with kernel just that column line. It is $H$ plus a constant and a form-convergent sum over nonzero shifts. On any feasible density of finite energy those shifts have zero total expectation by the relative tail estimate on [page B3](https://github.com/DelicateNorman/pc-90240-sparse/blob/f0278551315df77daa3213208db807d42b224ad1/bridge/estimates.md). Equality forces support on the kernel as on page 9 here.
* For $t^2\ge10.88$ the [original comparison, page 6](https://github.com/DelicateNorman/pc-90240-sparse/blob/f0278551315df77daa3213208db807d42b224ad1/support.md) already proves uniqueness among all feasible densities, with a pure optimizer.

It is these support statements, not just the optimality of a given shape among unassisted probes, that justify the inference. They complete the theorem.

## Scope of the certificate

The finite data are checked by the supplied scripts. The mathematical implications, including the form-domain and boundary arguments, require review. See [independent calculations and controls](checks.md) for checks separate from the proof. The first two-sector construction in [the proposal](https://github.com/DelicateNorman/triangular-reference-qubit/tree/7a67488c547d3aec354c8eab9fac8effa4eb0336) applied only near $\delta=1$; its assertion of a local optimum is not a premise of the new proof.
