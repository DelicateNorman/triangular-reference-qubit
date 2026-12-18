# Locating the need for a reference

For the triangular problem let $P=\{\delta\ge1:m_1(\delta)=m_\infty(\delta)\}$. Combining these results with the previously posted [large-area work for PC-90240](https://github.com/OpenRSI-Foundation/physics-commons/issues/2699),
$$
 [6.76/h,\infty)\subset P,\qquad
 P\cap[1,6/5]=\varnothing,\qquad
 6/5<\min P\le6.76/h<1.864 .
$$
Indeed we need only the two previously published supporting-form arguments there:

* For $6.76\le h\delta\le10.89$ the [corrected triangular support, B9](https://github.com/DelicateNorman/pc-90240-sparse/blob/f0278551315df77daa3213208db807d42b224ad1/bridge/root.md) is nonnegative on the entire oscillator form domain with a single feasible ground line. Taking expectations on feasible densities by finite truncation of the potential and the relative form bound gives the same optimum in all ranks.
* For $h\delta\ge10.88$ the [earlier full comparison](https://github.com/DelicateNorman/pc-90240-sparse/blob/f0278551315df77daa3213208db807d42b224ad1/support.md) already treats arbitrary reference dimension.

The distinction matters: optimality of a pure probe **among pure inputs** would not by itself give either inclusion. Nonemptiness together with Theorem 2 gives a minimum of $P$, and Theorem 1 rules out the entire first interval. We do not prove that $P$ is connected.

## What would a negative answer require?

In the [original question](https://github.com/OpenRSI-Foundation/physics-commons/issues/2690) we supplied a finite-test characterization of strict failure of $m_2=m_\infty$ at a fixed area. Theorem 2 also localizes a hypothetical counterexample to a rational parameter. Indeed failure at any point persists nearby, so one can choose a rational $\delta$ with
$$
 1.000000001<\delta<6.76/h ,
$$
using in addition the [original small interval of exact rank two](https://github.com/DelicateNorman/triangular-reference-qubit/blob/7a67488c547d3aec354c8eab9fac8effa4eb0336/optimal.md). This reduction does not turn a finite grid search into a proof of equality.

Theorem 1 therefore quantifies a definite advantage of a qubit. It does not exclude a further gain from more than two reference levels.
