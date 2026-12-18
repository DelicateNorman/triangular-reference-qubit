# Two components always suffice for feasibility

Write $H=2N+1=Q^2+P^2$, with $Q$ position and $P=-i\partial_q$. Rotate the lattice (a number rotation preserves cost) so a shortest generator is $ib$ and choose a mate with real part $\pi\delta/b$, where $b=\sqrt{h\delta}$. Up to phase, a displacement acts by translation by $\sqrt2\Re z$ and multiplication by $\exp(i\sqrt2\Im z\,q)$. Put
$$
 p=\sqrt2\pi/b,\qquad L=\delta p.
$$
Use the reference basis to write the joint wavefunction as
$$
 g(q)=p^{-1/2}\cos(\pi q/(2p))
 \binom{\cos(\pi q/(2L))}{\sin(\pi q/(2L))}\ \text{ for } |q|\le p
$$
and zero elsewhere. It is continuous at the endpoints and in the form domain. The squared length periodizes to $1/p$ with period $p$ by the complementary squared sines and cosines, giving normalization and all the required pure-modulation zeros. Every remaining translation is a nonzero multiple of $L$. At one step in either direction the two real unit columns are orthogonal pointwise. At two or more steps the supports are disjoint up to null sets. This works for arbitrary accompanying modulation.

The scalar derivative and column derivative are orthogonal. Direct integration gives
$$
 2m_2(\delta)+1\le
 p^2(1/3-2/\pi^2)+\pi^2/(4p^2)+\pi^2/(4L^2).
$$
This is not a proposed optimum.

## Attainment

Let $P_K$ project onto levels $0,\ldots,K-1$. Under an energy cap $B$, a density operator has outside mass at most $B/K$ and
$\|\rho-P_K\rho P_K\|_1\le2\sqrt{B/K}$
in trace norm, by expanding the difference in two terms and factoring each through $\rho^{1/2}$. Thus the capped set is precompact in trace norm. It is closed by lower semicontinuity of energy via its partial sums. A rank cap is closed by singular value continuity, as are all the bounded expectation constraints. Hence every finite minimum considered here is attained.
