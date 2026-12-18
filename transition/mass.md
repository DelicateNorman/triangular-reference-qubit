# Introducing a small odd-sector mass

Introduce a real parameter $p$ near zero. We use it as a mass only for $p\ge0$. At each nearby $t$ solve
$$
 \begin{aligned}
 A_t(d_p)w_p&=0, & f_t(w_p)+p f_t(y_p)&=e_0,\\
 A_t(d_p)y_p&=G_p y_p, & \|y_p\|^2&=1 .
 \end{aligned} \tag{4}
$$
Here $w_p,y_p$ belong to the same real sectors as before. At zero they are $w,y$, the multiplier is $d$, and $G_0=g$. For positive $p$, the squared norm of $w_p$ is $1-p$.

## Solvability and dependence on the mass

Use the same strong spaces as on page 4 for $(w_p,d_p)$, putting the second equation of the top row over two. Use the sector-one operator domain and a scalar for $(y_p,G_p)$ and a Hilbert vector and scalar for the bottom equations. The derivative in the unknowns at $p=0$ is block triangular. The first diagonal block is invertible by (2). The other diagonal block is
$$
 (\eta,k)\longmapsto((A_t(d)-g)\eta-k y,\ 2\langle y,\eta\rangle).
$$
It is invertible by the simple isolated eigenvalue. Its inverse is locally uniformly bounded into the graph domain: first solve on the complement using the gap, then bound $H\eta$ using $\|V_t(d-c)\eta\|\le4 a_*\|\eta\|_2$. The off-diagonal block is uniformly bounded by synthesis.

Consequently the local solutions are continuous in $t,p$ and have a continuous partial derivative in $p$. In detail, use the block inverse at zero mass for each $t$. The nonlinear terms in (4) are polynomials with locally uniform multilinear bounds by (1) and synthesis, so the correction iteration is contractive on a common small ball for all nearby $t$ and small $|p|$. The center and initial inverse on fixed inputs are continuous as before. At fixed $t$ the ordinary implicit function theorem applies in $p$; the derivative solves a linear system with the same continuity on fixed inputs by a Neumann series. This does not assert strong differentiability in $t$.

For sufficiently small parameters these are still the lowest lines in their sectors, by the gaps and continuity. Thus if $G_p=0$ and $p>0$, the pair $w_p,\sqrt p\, y_p$ realizes the unrestricted optimum: compare against the two-sector optimum from A as on page 6.
