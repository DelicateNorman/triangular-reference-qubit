# Surjectivity

We spell out the Fredholm step because a finite matrix inverse cannot establish solvability for the infinite alphabet. The argument adapts our [single-column reduction](https://github.com/DelicateNorman/pc-90240-interval/blob/d1b0c0dc33a1328a49a70da840300f088dcde91e/onto.md).

First $H^{-1}U-U D^{-1}:Y\to X_2$ is compact. With $R=(Q,P)$ and $d_p=\sqrt2(\Re\lambda_p,\Im\lambda_p)$, conjugation gives
$$
 H W_p=W_p(H+2d_p\cdot R+|d_p|^2).
$$
Thus
$$
 H U D^{-1}-U=U_{(H-1)u}D^{-1}
 +2\sum_j U_{R_j u}\operatorname{diag}(d_{p,j}/D_p).
$$
The diagonals tend to zero, and synthesis here is bounded even in the ambient complex spaces. The formulas hold first on finite sequences and then by closedness. This also proves $U:Y_2\to X_2$ is bounded.

Second $D C U D^{-1}-C U$ is compact on $Y$. On any fixed diagonal $p-q=k$ of the full synthesis Gram matrix the entries of the difference are multiplied relative to the original by $D_{q+k}/D_q-1$, tending to zero at infinity. Each diagonal difference is compact and the norms are summable in $k$ by the Gaussian decay of the trial correlations and the polynomial bound on this factor. The real projection commutes with $D$.

Now replacing $S$ by $H$ in the block operator is a compact change because the finite potential is bounded and $X_2$ embeds compactly in $X$. Eliminate $\xi$ with $H^{-1}$, identifying $Y_2$ with $Y$ by $D$. The remaining operator is up to sign
$$
 D C H^{-1}U=D C U D^{-1}+\text{compact}=C U+\text{compact}.
$$
Here $DC$ is bounded on $X_2$ by page 4. Hence the block operator is Fredholm of index zero, since $CU$ is invertible. The preceding injectivity estimate gives surjectivity and the inverse bound.
