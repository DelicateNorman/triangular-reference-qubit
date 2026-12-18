# Bounds needed at a putative boundary

Return to the $d>1$ case. This time take the sequence norm, using all six nearest entries for the lower bound. Each cross sequence against $\xi$ costs at most $1.02l$ by (4) and reversal of indices. From (2), $|f(\xi)|\le3.25z^2$ and $|f_0|\le5$ (use $U_{u_0}^*u_0$). Hence
$$
 |k-r|\le1.2\cdot10^{-6}+10^{-6}+2.04l+3.25z^2+5l^2<.00020 .
$$
This proves the claim of page 6 in all cases. In particular,
$$
 |x f(A)|\le .00025+40(.00020+l^2)<.00826. \tag{5}
$$

## Two derivatives on the small remainder

Put $j=\|H\xi\|$. On this particular remainder, (2) yields
$$
 \|U_\xi\|\le .8 j,\qquad
 \sum_{s=1,2}\|(N+5)^{1/2}R_s\xi\|^2\le j^2. \tag{6}
$$
Indeed the quadratic weight in the second estimate is
$n(n+4)+(n+1)(n+6)$ by the ladder relations. Above and including level six the ratios of $2.1 B(n)$ and this second weight to $(2n+1)^2$ are at most $.45$ and $.86$, respectively, by polynomial comparison. The only lower levels are zero and one. Their total squared mass is at most $.02 l^2$ by orthogonality to the trial vectors. Both weights there are at most 20, and $j\ge12.6l$ by Cauchy–Schwarz.

Project the eigen-equations off the trial lines. The omitted component of $H\xi$ has norm at most $4l$, since $\|Hu_i\|<4$. Equations (4), (6) and the residuals give
$$
 j\le 13 l+2\cdot10^{-5}+R(1.02+.8 j),\qquad j<.028.
$$
Indeed the shift by $\Delta$ on the projected trial component vanishes off its own line, and $\|V-\lambda\|<8.4$.

Suppose now $|b|=R$. We have by the reverse triangle inequality
$$
 \|Dw\|^2/R\ge R(.98-.8j)^2>.022 . \tag{7}
$$
Here the near-isometry in (4) is essential: a general relative bound on $D$ alone gives no such estimate.
