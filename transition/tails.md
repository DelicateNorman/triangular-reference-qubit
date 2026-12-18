# Shell tails and a separate Gram estimate

Use A's shells $\ell=\max(|i|,|j|,|i+j|)$ and put $q_\ell=3.4\ell^2$. On nonzero shells $q_\ell<x_p<5\ell^2$. For $\ell\ge L$ we have $q_\ell>2P$ for largest level $P=403$ in the uniform trial or $P=655$ at the point. As in A, p. 12, normal ordering bounds every entry through these levels by
$$
 T(P,\ell)=\exp(-q_\ell/2+P^2/q_\ell) q_\ell^P/P! .
$$
Both raw columns have absolute entry sum below two. Sum $6\ell\cdot4(1+5\ell^2)T(P,\ell)$ for either absolute tail including weight $1+x_p$. Successive ratios are below one half by the log bound $(2P+3)/\ell-3.4(2\ell+1)/2$. Twice the first term is below $10^{-35}$ and $10^{-40}$ in the two cases.

For the derivative of the uniform trial moments use $P+1$ and replace 4 by $10^4$. In fact the two ladder columns have absolute sums at most $2\sqrt{P+1}$ each, while $\|u'\|,\|v'\|<1$ gives absolute entry sums below nine. Use the radial identity on page 2 and the product rule. The bound is below $10^{-32}$.

## Individual bound for sector one

For the estimate $\|U_v\|<2.3$ the crude interpolation factor on an absolute sum would not suffice. From any point the nearest Chebyshev node is at $t$-distance at most $.00705\pi/(2M)$. Start at that node where the full absolute sum is below $5+10^{-35}$. Until the sum reaches $2.3^2$, we have
$$
 \left| \frac{d}{dt} f_t(v(t))\right|
 \le \frac{.65\cdot3\cdot16}{2.1324}+4.6 .
$$
Indeed on levels $n\ge1$ the radial derivative uses the total weight $n(n+4)+(n+1)(n+6)+(n+5)\le3(2n+1)^2$. The two trial derivatives cost $2\|U_v\|\|v'\|$ by synthesis and reversal. For the retained array multiply by $\sqrt{1+3L(L-1)}$ and the distance to the node. The resulting increase plus 5 and the omitted tail is strictly below $2.3^2$, as checked in [uniform.py](uniform.py). Thus the absolute sum cannot reach the threshold by continuity; the finite trial has uniformly converging tails.
