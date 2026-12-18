# A strong inverse in sector zero

For $a\in X_2$ and $b_0\in Y$ set
$$
 L_t(a,b_0)(\xi,b)=\left(A_t(b_0)\xi+U_a b,\ C_a\xi\right).
$$
We first solve $L_t(u,c)(\xi,b)=(q,e)$. Put $l=\|\xi\|$, $z=\|\xi\|_1$. Separating the vacuum in $\langle u,\xi\rangle=e(0)$ gives
$$
 l\le \frac{|e(0)|+\|u\|z/\sqrt{13}}{u_{\rm vac}}
 \le .016\rho+.281 z.
$$
Indeed the nonvacuum part has $H\ge13$ and the Euclidean triangle inequality combines its norm with its contribution to the vacuum coordinate.

Use A's anticommutator on $C_u H\xi$. The term $2x e$ costs at most $|De|$, the synthesis with $Hu$ costs $23l$ and the two quadratures cost $14z$. Applying $C_u$ to the first equation and testing it separately against $\xi$ gives
$$
 |b|\le1.01(1.01\rho+32l+14z),\qquad
 z^2\le8.3l^2+l\rho+|b|\rho/64.
$$
At $\rho=1,z=2.5$ the right side after substitution is below $z^2$, and its ratio to $z^2$ decreases. The leading coefficient also treats zero data. Hence $z\le2.5\rho$, $l\le.72\rho$, $|b|\le60\rho$, and
$$
 \|\xi\|_2\le\rho+8.3l+1.01|b|\le68\rho .
$$

## Surjectivity

We include the index argument used in our [area-band work](https://github.com/DelicateNorman/pc-90240-sparse/blob/f0278551315df77daa3213208db807d42b224ad1/bridge/onto.md). Replacing $S$ by $H$ is a compact change from $X_2$ to $X$. Elimination leaves, up to sign, $D C_u H^{-1}U_u$ acting on $Y$. This equals $C_u U_u$ plus a compact operator:

* $H U_u D^{-1}-U_u$ is compact by conjugation: its terms are syntheses of $(H-1)u,Qu,Pu$ with diagonal factors $1/D$ or linear functions of the shift divided by $D$. Use (1) for boundedness of $DC_u$ on $X_2$.
* $DC_u U_u D^{-1}-C_u U_u$ is compact by Gram diagonals. On offset $k$ the relative change $D_{p+k}/D_p-1$ vanishes at infinity. The norms sum by Gaussian times polynomial decay of the trial moments, and real projection commutes with $D$.

Thus the index is zero and the estimate proves invertibility.
