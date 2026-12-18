# Certifying the continuum

For each strip interpolate the finite overlap vector $r$ through shell 22 at $n=36$ nodes $s_j=\cos((j+1/2)\pi/n)$. The [check](strips.py) finds $e<4\cdot10^{-6}$ and $w<5\cdot10^{-5}$ at the nodes including the tail allowance. We interpolate the **entries**, not the norms.

For $s=\cos\theta$, the absolute cardinal coefficients are
$$
 \frac{|\cos(n\theta)|\sqrt{1-s_j^2}}{n|\cos\theta-s_j|}.
$$
Their sum is below four. As in [our no-reference work](https://github.com/DelicateNorman/pc-90240-sparse/blob/f0278551315df77daa3213208db807d42b224ad1/bridge/interpolation.md), use the continuous representation of the signed coefficients as
$(1+2\sum_{k=1}^{n-1}\cos(k\theta)\cos(k\arccos s_j))/n$.
Discrete orthogonality followed by Cauchy–Schwarz bounds the absolute sum of derivatives by $\sqrt{2\sum_{k=1}^{n-1} k^2}$. Check the 1024 equal-subinterval midpoints on $[0,\pi]$ with this Lipschitz margin.

## Interpolation remainder

For each entry, use $2^{1-n}$ times the supremum of the absolute $n$th derivative divided by $n!$ by the monic nodal polynomial. Majorize Taylor coefficients about any $s$ by a polynomial $U(X)$ formed from the absolute trial coefficients with $s^j$ replaced by $(1+X)^j$ and summed over levels and columns. A displacement derivative along its own ray acts by the constant generator times a unitary. Each generator raises the level cutoff by at most one, costing at most $b=2\sqrt{199+n}\cdot22\cdot .006\cdot1.91$ through order $n$, since $\sqrt h<1.91$. The product rule now bounds the total interpolation error in either norm by
$$
 1519\cdot50\cdot2^{1-n}[X^n]\exp(bX)U(X)^2<10^{-10}.
$$
Here $1519=1+3\cdot22\cdot23$ and all displacement lengths used are below 50.

For $w$ the weight at a new point is at most $1.012$ times the corresponding node weight within the strip. Adding the tail separately yields $e<.000017$, $w<.00021$. The right side of (2) minus $E$ increases with $E,F_0,e,w$. At $.24,1.00000001,.000017,.00021$ it is below $.00012$. This supplies the upper bound invoked on page 3 and proves Theorem 1.
