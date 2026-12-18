# Why the infinite tail cannot lower the bound

For $s\ge1$ and $x=|z|^2$, the photon generating function satisfies
$$
 \sum_{m\ge0}s^m|\langle m|W_z|n\rangle|^2
 =s^n e^{(s-1)x}\sum_{j=0}^n\binom nj\frac{(x(s-1)^2/s)^j}{j!}.
$$
To verify it apply $s^{N/2}W_z$ to the unnormalized exponential vector $e(v)=\sum v^n|n\rangle/\sqrt{n!}$. Normal ordering gives $e^{-x/2-\bar z v}e(\sqrt s(v+z))$. Its squared norm is
$$
 e^{(s-1)x}\exp\{s|v|^2+(s-1)(\bar z v+z\bar v)\}.
$$
Extract the coefficient of $v^n\bar v^n$ and multiply by $n!$. All series converge locally normally, including after the exponential weight. Bound the finite sum by $\exp(2(s-1)\sqrt{nx/s})$ using $\binom nj\le n^j/j!$ and retaining only equal indices in the square of an exponential series.

Write $P,R,Q$ for the level projections onto $[0,48),[48,300),[300,\infty)$ respectively. Our shifts have $x<57$. Taking $s=2$ and summing the squared column tails,
$$
 \|Q W_z P\|^2\le48\cdot2^{47-300}\exp(57+2\sqrt{47\cdot57/2}).
$$
Thus $\|QVP\|^2<10^{-10}$ even after multiplying the right side by $14^2$. Use $\|QVR\|<14$ on the middle block.

On $Q$ the operator in question minus $T I$ is at least $(601-14-2)I=585 I$. Completing a square, the total loss from mixed terms for a vector with lower part $p+r$, $p=Pp,r=Rr$, is at most
$$
 \|QV(p+r)\|^2/585
 \le (2\cdot10^{-10}\|p\|^2+2\cdot14^2\|r\|^2)/585 .
$$
This is covered by the margins on page 4. The argument holds on the form domain by truncation, so testing on mixed states of finite mean photon number is justified by spectral decomposition.
