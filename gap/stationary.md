# A necessary condition for equality

All unrestricted costs here are finite, by the [elementary two-component construction](https://github.com/DelicateNorman/triangular-reference-qubit/blob/7a67488c547d3aec354c8eab9fac8effa4eb0336/feasible.md) or by loss from the feasible pair at area parameter one on pages 6–8. They are positive: by attainment, zero would require the vacuum, which has no displacement zeros.

## Independent variations within an ensemble

At a given area let $\mu$ belong to the adjoint lattice: $W_\mu$ commutes with every alphabet displacement. Equivalently $\Im(\mu\bar z)\in\pi\mathbb Z$ for each alphabet point $z$. This is a full lattice by nonsingularity of the real alternating form. Multiplying the alphabet by a positive scalar divides its adjoint lattice by that scalar.

Suppose an unrestricted optimizing density is a sum of rank-one outer products of columns. For any two columns $v,w$ in the domain of $N$,
$$
 \left.\frac{d}{d\theta}\langle v,W_{e^{i\theta}\mu}w\rangle\right|_{\theta=0}=0 .
 \tag{3}
$$
To see it, take either Hermitian part $K$ of $W_\mu$. It is bounded on the graph domain of $N$ by displacement conjugation. On one column apply $\exp(i t K)$, keeping the rest fixed. This preserves trace and every constraint since $K$ commutes with the alphabet. Hence the derivative of its energy vanishes. First mixing any two such columns by a unitary on the column index does not change the density. Thus polarization gives zero matrix elements of $[N,K]$ between the columns. Combining Hermitian parts and using number rotation gives (3). This argument applies to a countable ensemble, since only finitely many columns are changed.

## Transport along an interval

If either weak inequality on page 1 were equality, the corresponding monotone function would be constant between the two areas. Fix an optimal input at the smaller area for loss, or at the larger area for amplification. Its outputs would then be optimal for every $q$ in an open subinterval of $(0,1)$. Pick one nonzero spectral column $f$ of the fixed input; for loss choose a nonconstant Bargmann function, possible since the input is not the vacuum.

By page 9 its output columns, ignoring nonzero scalar factors, are $q^{N/2}\phi$ with $\phi$ ranging over the span of $f^{(j)}$ for loss or $u^j f$ for amplification. These are entire functions interpreted by number scaling; the scaled columns are in every power domain by exponential decay. Equation (3) extends to all pairs in these spans.
