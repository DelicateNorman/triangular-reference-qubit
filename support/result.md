# A qubit suffices at every triangular area

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST) / 18 December 2026 UTC

We give a proposed full answer to [Physics Commons proposal #2690](https://github.com/OpenRSI-Foundation/physics-commons/issues/2690). Put
$$
 N=a^\dagger a,\quad [a,a^\dagger]=1,\quad H=2N+1,\quad
 W_z=\exp(za^\dagger-\bar z a),\quad
 \omega=e^{i\pi/3},\quad t=\sqrt{2\pi\delta/\sqrt3}.
$$
Let $m_r(\delta)$ be the minimum of $\operatorname{Tr}(N\rho)$ on finite-energy signal densities of rank at most $r$ satisfying
$$
 \operatorname{Tr}(\rho W_z)=0,\qquad
 0\ne z\in t(\mathbb Z+\omega\mathbb Z).
$$
Use infinity for infeasibility and no rank cap for $r=\infty$. Purification and the Weyl product make this precisely the photon cost of perfect discrimination of the alphabet with reference dimension at most $r$.

**Theorem.** For every real $\delta\ge1$,
$$
 m_2(\delta)=m_\infty(\delta).
$$
The optimal unrestricted reduced density operator is unique. It has rank two on $1\le\delta\le1.2535$ and rank one on $\delta\ge1.27$. In between, uniqueness and the rank bound still hold. No symmetry assumption, cutoff or rationality restriction is imposed on the optimization. A finite numerical certificate enters the proof.

## Division of the argument

* We prove the assertion for $1.904\le t\le2.6$. The rest, $t^2\ge6.76$, follows from our earlier [PC-90240 support results](https://github.com/OpenRSI-Foundation/physics-commons/issues/2699) as detailed at the end. Since $1.904^2<2\pi/\sqrt3$, the ranges cover the question.
* Our [previous comparison](https://github.com/DelicateNorman/triangular-reference-qubit/blob/76d90f55e187a7f8da3bc99ee9eff0c56a1ee763/gap/proof.pdf) establishes a strict advantage over rank one through $\delta=1.2$, but does not establish equality with unlimited reference. The present proof does not need that comparison.
* On the new interval we first specify the trial estimates used, then prove the theorem from them. The verification section gives the finite calculations and controls errors between samples and at infinity. The principal step is exclusion of the boundary in a dual maximization. It works across a change of rank, with no assumption of a nonzero gap between the two possible lowest lines.
