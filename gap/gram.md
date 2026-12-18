# Correcting every displacement at once

For a two-component trial $f$, let $F$ send the unit array at $p$ to $W_{\sqrt{h\delta}z_p} f$, applying each displacement to both columns. Write $\lambda_p=\sqrt{h\delta}z_p$ and
$$
 r_p=\langle f,W_{\lambda_p}f\rangle-\mathbf1_{p=0},\quad
 e=\sum_p|r_p|,\qquad w=\sum_p|\lambda_p|\,|r_p|.
$$
Suppose $e<1$, $w<\infty$. By the Weyl law the matrix $R=F^*F-I$ has entry moduli $|r_{q-p}|$. Thus $F$ is bounded, $\|R\|\le e$ and $F(I+R)^{-1/2}$ is an isometry. The image $g$ of the origin unit array under this isometry is an exact feasible pair. Indeed $W_{\lambda_p} F=F L_p$, where $L_p$ is translation on the coefficient array with the Weyl product phase on each entry. This unitary sends the origin to the $p$th basis vector, and commutes with $F^*F$ by the intertwining identity, hence with its inverse square root. The images of the basis vectors are therefore precisely the displacements of $g$.

## Energy bound

Write $b=(I+R)^{-1/2}\mathbf e_0$. The absolute values of the coefficients in the inverse-square-root series sum at $e$ to $(1-e)^{-1/2}$. The $j$th power of $R$ applied to the origin has absolute sum at most $e^j$ and first absolute moment at most $je^{j-1}w$ for $j\ge1$, by convolution and subadditivity of displacement length. Therefore
$$
 \sum|b_p|\le(1-e)^{-1/2},\qquad
 \sum |\lambda_p|\,|b_p|\le w/[2(1-e)^{3/2}].
$$
Since $aW_z=W_z(a+z)$, the series for $g=Fb$ converges even in the graph norm of $a$. With $E=\|af\|^2$ and $F_0=\|f\|^2$ this gives
$$
 m_2(\delta)\le\|ag\|^2\le
 \left(\sqrt{E/(1-e)}+\frac{\sqrt{F_0}\,w}{2(1-e)^{3/2}}\right)^2.\tag{2}
$$
The correction uses only linear combinations of translates of the same two columns and introduces no new reference direction.
