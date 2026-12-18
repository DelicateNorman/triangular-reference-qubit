# Between nodes

Interpolate scalar Rayleigh residuals, vector eigen-equation residuals, and the **entries** of the moment arrays (not their norms). The remainder is bounded by $2^{1-M}$ times the maximum norm of the $M$th derivative divided by $M!$, by the monic nodal polynomial and real linear functionals of norm one.

For each polynomial $p$ in $s$ use $\widehat p(X)=\sum |p_j|(1+X)^j$ to dominate absolute Taylor coefficients about any point in the strip. For an individual column let $U$ sum the majorants of its level entries. For a displacement at $t z$, a majorant for the action on that column before accounting for $U$ is
$$
 J_z(X)=\exp(2\sqrt{P+M}\,|z|\,t' X), \qquad t'=dt/ds .
$$
This follows through order $M$ because its generator raises the level cutoff by at most one per application, with norm cost at most $2\sqrt{P+M}|z|t'$ on the successive inputs. The remaining displacement is unitary.

Put $C(X)=\sum_p\widehat{c_p}(X)J_{z_p}(X)$. Multiply $[X^M]$ of these majorants by $2^{1-M}$:

* $CU$ for the eigen-equation vector and $(C+\widehat e)U^2$ for the Rayleigh residual. The omitted nonpotential polynomial terms have degrees at most 36, less than $M$.
* $J_{L-1}U^2$ per entry for the moments, and the sum of the two such bounds weighted by $\widehat{1-r}$ and $\widehat r$ for the trial mixture. The finite array has at most 2000 entries.

[cover.py](cover.py) checks errors below $10^{-8}$ for the vector, $10^{-11}$ for the Rayleigh test, $10^{-8}$ in absolute sum for either column's moment array, $10^{-9}$ in sequence norm for the mixture, and $10^{-6}$ in weighted sequence norm for the mixture.

## Passing to the stated constants

Use the node bounds times four, allowing another factor 1.04 for weights $x$ since $t$ changes by at most .03 within a strip. Add the remainders and tails. For the weighted difference of the individual arrays the interpolation remainder costs at most $2\cdot 7(L-1)^2\cdot10^{-8}$. For the mixture absolute sum use $\sqrt{2000}$ times the finite sequence norm. Dividing each raw moment and Rayleigh residual by its squared column norm (within $10^{-10}$ of one) and adjusting the mixed trial's second energy by at most $2\cdot10^{-12}$ gives the page 4 bounds. For the weighted normalization correction one can use $7(L-1)^2$ times the unweighted absolute sum of each column on the finite shells.
