# Optimality, uniqueness and rank

Every feasible density of finite cost has zero expectation against $V+D$, first by finite truncation and then by (2) on its spectral vectors, using the sum of their weighted form energies. Hence
$$
 1+2\operatorname{Tr}(\rho N)\ge\lambda .
$$
The ground list $w$ attains equality with rank at most two. Any other optimizer is supported on the same ground space, by nonnegativity after subtracting $\lambda$.

When there are two ground lines, choose their unit vectors $v_i$ with positive inner products against $u_i$. Such a choice is possible by the complement bound on page 5. Write $v_i=\alpha_i u_i+\eta_i$, $\eta_i\perp u_i$. Testing the equation against $\eta_i$ gives
$$
 .32\cdot12.6\,\|\eta_i\|\le
 \alpha_i(2\cdot10^{-5}+5R).
$$
Indeed the scalar multiple of the trial line drops out and $\|U_{u_i}\|\le5$. Consequently $\alpha_i>.999$ and $\|v_i-u_i\|<.032$. The two diagonal nearest-shift moments remain distinct, since $.45/\sqrt6>4\cdot.032$, and the cross entry remains nonzero, since $.075>2\cdot.032$.

For the six nearest displacements rotate through multiples of $\pi/3$. The diagonal entries stay fixed and the two cross entries acquire opposite first harmonics, since the sectors differ by one. Vanishing of the constant harmonic and trace one uniquely determine the diagonal weights. Vanishing of one first harmonic forces zero coherence by the nonzero cross entry and Hermiticity. This proves uniqueness, also immediate for a single ground line.

## Two explicit rank intervals

The trial data give $r>.00021$ for $\delta\le1.2535$. Thus $k>0$ by page 7, while $1-k-l^2>0$ as well, giving rank two. For $\delta\ge1.27$ in the new range they give $\Delta>.13$. A sector-one ground line would imply, by testing against $u_1$,
$$
 \alpha_1(\Delta-\epsilon)\le2\cdot10^{-5}+5R ,
$$
impossible since $\alpha_1>.999$. So the rank is one. We make no assumption or claim about the number of changes of rank between these two intervals.
