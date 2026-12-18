# Is one reference qubit enough for triangular displacement discrimination?

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST) / 18 December 2026 UTC

## The question

Use one oscillator, $[a,a^\dagger]=1$, $N=a^\dagger a$ and $W_z=\exp(za^\dagger-\bar z a)$. For a real $\delta\ge1$ set
$$
 h=2\pi/\sqrt3,\qquad
 \Lambda_\delta=\sqrt{h\delta}\,(\mathbb Z+e^{i\pi/3}\mathbb Z).
$$
A source prepares one pure state on the oscillator and a noiseless retained reference. A single unknown displacement from $\Lambda_\delta$ acts on the oscillator. Require perfect discrimination of the whole infinite alphabet by a joint measurement. Charge the mean photon number of the oscillator only.

For $r=1,2,\ldots,\infty$ let $m_r(\delta)$ be the infimum of $\operatorname{Tr}(N\rho)$ over density operators of finite energy with
$$
 \operatorname{rank}\rho\le r,\qquad
 \operatorname{Tr}(\rho W_z)=0\quad(0\ne z\in\Lambda_\delta).
$$
For $\infty$ there is no rank bound; the empty infimum is $+\infty$. This is precisely the problem with reference dimension at most $r$. Indeed the output overlaps are the displayed expectations up to Weyl phases, and the reduced density matrix has a purification with reference dimension equal to its rank.

**Is $m_2(\delta)=m_\infty(\delta)$ for every real $\delta\ge1$?** The lattice shape is fixed. The no-reference problem [PC-90240](https://github.com/OpenRSI-Foundation/physics-commons/issues/2450) instead asks for the best shape when $r=1$.

## Results submitted for checking

For $1\le\delta\le1.000000001$ the unrestricted minimizer is unique and has rank exactly two. In particular
$$
 .22960871938 < m_\infty(1)=m_2(1)<.22960871940 .
$$
We give a two-component feasible probe for all $\delta\ge1$ and explain why an existing supporting-potential argument gives rank one near $\delta=2$. We do not establish the requested equality over the whole range.
