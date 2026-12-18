# Why the sign decides the rank

The eigenvalue and eigenvector $g,y$ are continuous, the latter in operator-domain norm. Indeed $A_t(d)$ is continuous as an operator from $\operatorname{Dom}H$ to Hilbert space in **operator norm between these spaces**. Approximate $d$ in sequence norm by finite arrays and use $\|U_z\|\le4\|Hz\|$. For finite arrays strong displacement continuity becomes uniform on a compact image of the graph unit ball. The resolvent identity and a contour around the simple isolated eigenvalue now give the assertion locally. The same reasoning applies on the whole oscillator.

For a feasible density, the expectation of $A$ equals that of $H$ plus $d(0)$ by form convergence as in A. The pure state on $w$ thus has $H$-energy $-d(0)$. It is the unique minimizing density **within sector zero**. A supplies a global optimizer supported on sectors zero and one. Thus:

* If $g\ge0$, the comparison with $A$ on these sectors proves that $w$ is globally optimal, also at zero. Uniqueness comes from A.
* If $g<0$ and the optimum were pure, it would be on a sector-zero line by A. It would have to equal the state on $w$. Let $\tilde d$ be the supporting array from A, with the ground energy subtracted at index zero. Then both $A_t(\tilde d)$ and $A_t(d)$ kill $w$. But $\|U_w b\|=|b|$ on the full sequence space because the lattice translates of $w$ are orthonormal. Hence $\tilde d=d$, contradicting $g<0$ since $A_t(\tilde d)$ is nonnegative on the entire oscillator.

Therefore a negative $g$ is equivalent to rank two. At any zero of $g$ the same argument gives $\tilde d=d$. There the two ground lines have unequal diagonal nearest moments and a nonzero cross entry by A. The rest of the spectrum is bounded away from zero.

## The slope problem

The signs at the ends of $I$ are already far from the trial uncertainty. To rule out multiple crossings we need a slope estimate for $g$, not just accuracy in value. We will prove
$$
 g\in C^1(I),\qquad |g'-\beta'|<3,\qquad g'>5 .
$$
At the interval endpoints derivatives are one-sided. The argument will not require differentiability of the exact multiplier in its strong norm.
