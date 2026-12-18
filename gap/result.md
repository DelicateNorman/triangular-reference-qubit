# A strict advantage from one reference qubit

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST) / 18 December 2026 UTC

In [proposal #2690](https://github.com/OpenRSI-Foundation/physics-commons/issues/2690) the triangular alphabet of oscillator displacements is
$$
 \Lambda_\delta=\sqrt{h\delta}(\mathbb Z+\omega\mathbb Z),
 \qquad h=2\pi/\sqrt3,\qquad \omega=e^{i\pi/3},\qquad \delta\ge1.
$$
Write $W_z=\exp(za^\dagger-\bar z a)$ with $[a,a^\dagger]=1$ and $N=a^\dagger a$. Let $m_r$ be the infimum of $\operatorname{Tr}(\rho N)$ over oscillator densities of finite energy and rank at most $r$, with $\operatorname{Tr}(\rho W_z)=0$ for all nonzero alphabet points. Take $+\infty$ for infeasibility and no rank cap for $r=\infty$. An $r$-dimensional retained reference realizes exactly this rank constraint by purification; the Weyl product turns distinct output overlaps into the indicated moments up to phase.

**Theorem 1.** For every real $1\le\delta\le6/5$,
$$
 m_1(\delta)>m_2(\delta)+1/6000 .
$$
No symmetry of the scalar probe is assumed. We give two separate certificates: a lower bound for **all** pure inputs and a family of feasible two-component probes. The proof covers the whole interval, including irrational areas. The very short interval starting at 1 in the [proposal materials](https://github.com/DelicateNorman/triangular-reference-qubit/tree/7a67488c547d3aec354c8eab9fac8effa4eb0336) has a stronger conclusion there, identifying the unrestricted optimizer. We leave $m_2=m_\infty$ open in general.

**Theorem 2.** Write $m=m_\infty$. For $1\le d<D$,
$$
 Dm(D)<d m(d), \qquad d(1+m(d))< D(1+m(D)).
$$
Thus the unrestricted cost is locally Lipschitz. Each set $\{\delta:m_r(\delta)=m(\delta)\}$ is closed relative to $[1,\infty)$. In particular any failure of the qubit conjecture would persist on a relative open interval.

**Route.** Pages 2–5 compare with pure inputs. Pages 6–8 construct the two-component probes. The last part proves the strict channel inequalities without numerical assumptions. The cost inequalities for the three reference dimensions must be kept distinct: the channel used in the lower bound need not preserve rank.
