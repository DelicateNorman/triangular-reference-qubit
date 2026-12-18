# Squaring before compression and interpolating

The squared norm $\|(H+V-e)w\|^2$ is
$$
 \|(H-e)w\|^2+2\sum_p c_p(G_p-e f_p)
 +\sum_{p,q} c_pc_q\cos\!\left(\tfrac{\sqrt3}2t^2\det(p,q)\right) f_{p+q}.
$$
This uses the Weyl product before taking matrix elements. Every sum index $p+q$ lies within the retained shells; the cosine is unchanged under reversal of the determinant sign. There is no dropped positive tail in this identity.

## Tails for the moment tests

For $P=6n-5$ the largest trial level, let $q_\ell=2.7\ell^2$. When $\ell\ge L$ we have $x_p\ge q_\ell>2P$. In the matrix element on page 11 the absolute last term ($a=j$) is at most $e^{-q_\ell/2}q_\ell^P/P!$, since each level factor $x^{j/2}/\sqrt{j!}$ increases up to level $P$ and the combined majorant decreases in $x$. Terms $b$ steps back cost at most $(P^2/q_\ell)^b/b!$ relative to the last. The absolute tail sum for either raw column, including weight $1+x_p$, is therefore bounded by the sum over $\ell\ge L$ of
$$
 6\ell\cdot 4(1+7\ell^2)e^{-q_\ell/2+P^2/q_\ell}q_\ell^P/P! .
$$
The log ratio is at most $(2P+3)/\ell-2.7(2\ell+1)/2$. [cover.py](cover.py) bounds the ratio by $1/2$ and twice the first term by $10^{-11}$.

## Interpolation constants

For $\theta_j=(j+1/2)\pi/M$, $0\le j<M$, the cardinal coefficients at $s=\cos\theta$ are
$$
 \frac{1+2\sum_{k=1}^{M-1}\cos(k\theta_j)\cos(k\theta)}{M}.
$$
Their absolute sum has Lipschitz constant at most $\sqrt{2\sum_{k=1}^{M-1}k^2}$ in $\theta$, by discrete cosine orthogonality and Cauchy–Schwarz. At the midpoints of 4096 equal intervals of $[0,\pi]$, sum the absolute values using the equivalent formula
$|\cos(M\theta)|\sin\theta_j/(M|\cos\theta-\cos\theta_j|)$.
Adding the midpoint allowance gives a bound below four in all three cases.
