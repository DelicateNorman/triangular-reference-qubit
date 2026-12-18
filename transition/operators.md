# Fixed spaces and radial motion

Use $p=(i,j)$, $z_p=i+\omega j$, $W_p=W_{t z_p}$, $x_p=t^2|z_p|^2$, $D_p=1+2x_p$. For real number coefficients use $X$ for sector zero, $X_2=X\cap\operatorname{Dom}H$. Use $Y$ for real square-summable arrays invariant under triangular rotations and reflection, **including** the origin, and $Y_2$ for arrays with $|De|<\infty$. These spaces are fixed since the weights at all $t\in I$ are equivalent. Write $|\cdot|$ for sequence norm, $\|w\|_j=\|H^{j/2}w\|$, $\|w\|=\|w\|_0$.

With inner products linear on the right set
$$
 \begin{gathered}
 V_t(d)=\sum_p d_p W_p,\qquad A_t(d)=H+V_t(d),\qquad U_w d=V_t(d)w,\\
 \Gamma_t(w,h)_p=\langle W_p w,h\rangle,\quad
 f_t(w)=\Gamma_t(w,w).
 \end{gathered}
$$
For $w\in X_2$ the real adjoint $C_w$ of $U_w:Y\to X$ projects $\Gamma_t(w,\cdot)$ onto $Y$ and is the derivative of $f_t/2$. The same notation applies in sector one. Autocorrelations have the required symmetries by parity and conjugation.

## Estimates

From A, pp. 2–3, $\|U_w\|\le4\|w\|_2$ and $|\Gamma_t(w,h)|\le .65\|(N+5)^{1/2}w\|\|(N+5)^{1/2}h\|$. For $w,h$ in the operator domain, not necessarily in the same sector,
$$
 |D\Gamma_t(w,h)|\le20\|w\|_2\|h\|_2,\qquad
 |\partial_t\Gamma_t(w,h)|\le4\|w\|_2\|h\|_2 . \tag{1}
$$
For the first, use A's anticommutator (1). The two $H$ pairings each cost 4. The two quadrature terms together cost $2\cdot.65\cdot6$, since the sum of the squared $(N+5)^{1/2}$ norms of $Qw,Pw$ has weight $n(n+4)+(n+1)(n+6)\le6(2n+1)^2$. Add $.65\cdot5$ for the unweighted term. For radial motion use
$$
 t\partial_t W_p=a W_p a^\dagger-a^\dagger W_p a-W_p.
$$
This follows by displacement conjugation. Pair it and use $.65(6+5)/t<4$. Prove first on finite columns and pass by uniform bounds; all fixed-input expressions, including this derivative in sequence norm, are continuous by approximation.
