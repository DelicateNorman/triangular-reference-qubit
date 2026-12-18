# The single rank change for a triangular alphabet

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST) / PC-90286 / 18 December 2026 UTC

In the [triangular displacement question](https://github.com/OpenRSI-Foundation/physics-commons/issues/2690) take $N=a^\dagger a$, $H=2N+1$, $W_z=\exp(za^\dagger-\bar z a)$, $\omega=e^{i\pi/3}$ and $t=\sqrt{2\pi\delta/\sqrt3}$. The cost $m_j$ minimizes $\operatorname{Tr}(N\rho)$ over densities of rank at most $j$ with vanishing displacement expectation at every nonzero point of $t(\mathbb Z+\omega\mathbb Z)$. Use no rank cap for $j=\infty$.

**Theorem.** The unique unrestricted optimal signal density has rank two for $1\le\delta<\delta_c$ and rank one for $\delta\ge\delta_c$, with
$$
 1.25370029445<\delta_c<1.25370029465 .
$$
Moreover, as $\delta\uparrow\delta_c$, its smaller positive eigenvalue is asymptotic to a positive constant times $\delta_c-\delta$. The photon saving $m_1-m_2$ is asymptotic to a positive constant times $(\delta_c-\delta)^2$.

## Dependence on the all-area argument

This supplement uses [our proposed all-area proof](https://github.com/DelicateNorman/triangular-reference-qubit/blob/a0fa0194c9e6f348262c32307eb50776da2dfb4a/support/proof.pdf), hereafter **A**. A does not depend on this supplement. It suffices to treat
$$
 I=[2.1324,2.1465]\quad\text{in }t ,
$$
which contains the images of $[1.2535,1.27]$. We use three conclusions from A on this interval. The global optimizer is unique. It is a mixture of at most one real line from each of the number sectors 0 and 1 modulo six, with an occupied sector-zero line (A, pp. 5–9: $k\le r+.0002$ and $l<.000095$). There is a real invariant supporting potential whose shifted operator is nonnegative with kernel contained in those two sectors, at most one line each.

We construct a **different** potential, optimized just in sector zero, and track its lowest sector-one eigenvalue $g(t)$ relative to the sector-zero ground energy. The transition is its unique zero. The derivative argument uses matrix elements and a transposed linear problem. Bare displacements need not vary continuously in operator norm.
