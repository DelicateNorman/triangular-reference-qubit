# Linear inverse estimate

Consider
$$
 S\xi+U b=v,\qquad C\xi=e,\qquad (\xi,b)\in X_2\times Y ,
$$
with data norm $\rho=\mathcal R(v,e)$ on $X\times Y_2$. Put $l=\|\xi\|$, $p=\|P_0\xi\|$ and $z=\|(I-P_0)\xi\|_1$.

Off the two lines in these sectors, $H$ is at least $12.8$ in form sense. Indeed an orthogonal vector in sector $i$ has squared fraction at level $i$ at most $1-.993^2$, and the next level is six higher. Thus $S$ on this complement dominates $.55 H$, and $\|S P_0\|<10^{-7}$ since $10^{-8}/.42<10^{-7}$ throughout page 8’s interval.

The projection estimate implies
$$
 p\le2(|e|+1.01\cdot.29 z)\le.02\rho+.59z,\quad
 l\le.02\rho+.9z,\quad
 \|\xi\|_1\le.04\rho+2.2z .
$$
The last bound uses $\|g_i\|_1<1.8$. From the anticommutator on page 6, after taking real projection onto $Y$,
$$
 |C H\xi|\le |De|+6l+6\|\xi\|_1 .
$$
Here $2|\lambda_p|^2e_p$ costs at most $|De|$ in sequence norm, and the two middle terms in the anticommutator together cost $2\cdot3\|\xi\|_1$ by the stacked estimate. Apply $C$ to the first equation and use the Gram inverse (combine $1.01\|v\|+|De|\le1.01\rho$):
$$
 |b|\le 1.01\left(1.01\rho+(6+1.01\cdot5.62)l+6\|\xi\|_1\right).
$$
Testing against $\xi$ gives
$$
 .55z^2\le l\rho+.01\rho |b|+2\cdot10^{-7}l^2 .
$$
Substitution forces $z\le2.3\rho$: at $\rho=1,z=2.3$ the upper bound on the right is smaller, and its ratio to $z^2$ decreases. The leading coefficient also settles zero data. Hence
$$
 |b|\le58\rho,\qquad \|\xi\|_2\le\rho+5.62l+1.01|b|\le80\rho.
$$
