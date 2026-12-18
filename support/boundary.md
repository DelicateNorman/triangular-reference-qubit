# Excluding the boundary

For any list in the operator domain set
$$
 \mathcal B(v)=\sum_{s=1,2}\langle D R_s v,R_s v\rangle+
 \Re\langle Dv,(V-\lambda)v\rangle .
$$
By (1) and (3) the eigen-equation gives
$$
 -\|Dw\|^2=\Re\langle Dw,(H+V-\lambda)w\rangle
 =\mathcal B(w)+\tau\sum_p x_p b_p^2.
$$
Use symmetric finite truncations of $D$ in the pairing before taking limits. The two terms in $\mathcal B$ converge by (2), since $R_s w$ has finite form norm and $w$ is in the operator domain. The remaining term is nonnegative at every truncation, so no prior weighted summability of $b$ is assumed.

On $A$ the same identity, (4), (5) and the trial estimates give
$$
 |\mathcal B(A)|/R\le .00826+1.02(2\cdot10^{-5}+|\epsilon|)+5\Delta k<.00829 .
$$
Indeed the $\Delta$ term is diagonal in column one and costs at most $\Delta k\,\|U_{u_1}\|$. For the two quadrature terms the change from $A$ to $w$ divided by $R$ costs at most
$$
 22z+.65 j^2
$$
by the stacked synthesis estimate and (2), (6). For the other term use
$$
 \|U_{(V-\lambda)A}\|\le 8.4\cdot1.02 .
$$
To see this, synthesizing translates of $W_p A$ is synthesizing translates of $A$ after a unitary translation and phase change of the coefficient array. Sum with the absolute coefficients of the potential and scalar. Expanding the pairing now costs at most
$$
 R\left(2\cdot8.4\cdot1.02 l +.8j\cdot8.4 l\right)
$$
for the two mixed terms and the remainder. In total
$$
 \|Dw\|^2/R\le |\mathcal B(w)|/R
 \le .00829+22z+.65j^2+17.136l+6.72jl<.018.
$$
This contradicts (7). Therefore $|b|<R$ and (3) gives **all** displacement zeros. No invertibility of a derivative in the mixture weight or a fixed lower bound on that weight was required.
