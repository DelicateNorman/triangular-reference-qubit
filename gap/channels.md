# Two transports of unrestricted densities

We give details for Theorem 2, including the loss identity used in Theorem 1. These are the standard pure loss and quantum-limited amplifier channels; see [Weedbrook et al.](https://arxiv.org/abs/1110.3234v1), §§II and V. Let $0<q<1$. The respective output columns on an input vector $f$ are, for $j\ge0$,
$$
 \frac{(1-q)^{j/2}}{\sqrt{j!}}q^{N/2}a^j f,
 \qquad
 \sqrt q\,\frac{(1-q)^{j/2}}{\sqrt{j!}}(a^\dagger)^j q^{N/2} f .
$$
Use their rank-one outer products and sum, extending linearly to densities. On input level $n$ these columns have squared norms $\binom nj q^{n-j}(1-q)^j$ at level $n-j$ (zero for $j>n$), and $\binom{n+j}j q^{n+1}(1-q)^j$ at level $n+j$. These sum to one in either case by the binomial series. Each column preserves orthogonality of distinct surviving levels, so the formulas give bounded column maps even if $f$ is outside the domain of $a^j$. They transform mean cost $x$ to $qx$ and $(x+1)/q-1$ respectively.

## Displacements

In the Bargmann representation $|n\rangle=u^n/\sqrt{n!}$ with planar Gaussian measure $e^{-|u|^2}d^2u/\pi$, one has $a=\partial_u$, $a^\dagger=u$, and
$W_z f(u)=e^{zu-|z|^2/2} f(u-\bar z)$.
Stack the columns as coefficients of $v^j/\sqrt{j!}$ for an environment variable $v$. The input $e^{tu}$ gives respectively
$$
 \exp(\sqrt q\,tu+\sqrt{1-q}\,tv),
 \qquad \sqrt q\,\exp(\sqrt q\,tu+\sqrt{1-q}\,uv).
$$
Taking the matrix element from parameter $t$ against parameter $s$, the result for $W_z$ is
$$
 \exp\{\bar s t+\alpha(z\bar s-\bar z t)-\beta |z|^2\},
$$
with $(\alpha,\beta)=(\sqrt q,1/2)$ and $(1/\sqrt q,1/q-1/2)$. Indeed integrate first in $v$, then in $u$ using $\int e^{-b|u|^2+cu+d\bar u}d^2u/\pi=e^{cd/b}/b$ for $b>0$; in the second case the $v$ integral contributes $e^{(1-q)\bar u(u-\bar z)}$.

By totality, the output characteristic function is $\chi(\alpha z)e^{-(\beta-\alpha^2/2)|z|^2}$. Thus input area parameter $d$ goes to $d/q$ or $qd$. This proves the weak versions of both inequalities on page 1.
