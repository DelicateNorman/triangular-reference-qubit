# What remains to check globally

For $|\delta-2|\le10^{-6}$, our proposed [PC-90240 interval argument](https://github.com/OpenRSI-Foundation/physics-commons/issues/2679), specifically its [supporting form](https://github.com/DelicateNorman/pc-90240-interval/blob/d1b0c0dc33a1328a49a70da840300f088dcde91e/root.md), gives a feasible single column with a nonnegative supporting operator and a one-dimensional kernel. The spectral-sum argument on page 12 therefore also gives the unrestricted optimum there, uniquely of rank one. This uses the supporting form, not just optimality among pure probes.

These local results leave open whether a larger reference can ever improve the minimum. In particular, a negative formal weight in a continuation of the two-sector model does not rule out a different optimal state of rank at most two.

## A finite obstruction for a strict gap

Fix a finite photon budget $B\ge0$ and $\delta$. For each positive integer $K$ seek a positive semidefinite matrix $T$ on the first $K$ levels with
$$
 \operatorname{rank}T\le2,\quad 1-B/K\le\operatorname{Tr}T\le1,\qquad
 \operatorname{Tr}(NT)\le B .
$$
Require also $|\operatorname{Tr}(TW_p)|\le 2\sqrt{B/K}$ on all nonzero shells through $K$, embedding $T$ by zero.

If $m_2\le B$, page 2 supplies such matrices by truncation. Conversely, if every test passes, the same trace norm compactness (valid also with trace at most one) gives a subsequential limit of trace one, rank at most two and cost at most $B$. Every fixed displacement constraint holds in the limit. Thus a strict gap would admit a finite infeasibility proof target for some $m_\infty<B<m_2$. One must also prove the unrestricted upper bound.

## Related questions

[Becker et al., Theorem 1](https://arxiv.org/abs/2006.06659v3) treat two unitary channels. [Oh et al., Theorems 1–2](https://arxiv.org/abs/2402.18809v2) concern learning random displacement channels. Neither result directly compares optimal reference dimensions under simultaneous exact zeros for an infinite alphabet.
