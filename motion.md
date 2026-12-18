# A certified right interval

Take $1\le\delta\le1+10^{-9}$, $t=\sqrt\delta$, so $0\le t-1\le\epsilon=5\cdot10^{-10}$. Write $z=\lambda_p(1)$, $X_z=za^\dagger-\bar z a$. Then
$$
 \partial_t W_{tz}=W_{tz}X_z,\qquad \|X_z v\|\le\sqrt2 |z|\,\|v\|_1 .
$$
The trial norms of orders $0,1,2,3$ are below $1.01,1.21,2,6$, and $\sum |z|\,|c^0_p|<10$ by [ball.py](ball.py). Therefore $\|Su\|<10^{-8}$ by adding $10\sqrt2\cdot1.21\epsilon$ to the center residual. The level-two expectation (initially above $3.767$) changes by at most $10\sqrt{10}\epsilon$. Each nearest matrix element on the $g_i$ changes by less than $10^{-8}$, so the two-column singular bound, initially above $.51$, stays above $.5$ by the Frobenius perturbation bound.

On shells through 36 there are fewer than 4000 points with $|z|<70$, $D_p<10000$. The norms of $F'(1)$ here without and with weight $D(1)$ are below $1.30,15$. For the radial derivative of each polynomial term on page 6 replace its polynomial $P(x)$ by $(d-x)P(x)+2xP'(x)$, differentiating at $t=1$. Moreover $|F_p''(t)|\le\|X_z u\|^2<16000$ by moving one generator to the other side. Thus the sequence Taylor remainder here has norm at most $r=64\cdot8000\epsilon^2$. The page 7 tail applies uniformly since $x$ increases and stays below $b$. Using $D(t)\le1.01D(1)$,
$$
\begin{aligned}
 \mathcal R(Su,(F-e_0)/2)&\le 10^{-8} + 1.01\cdot10^{-9}\\
 &\quad +(146\epsilon+10100r)/2+10^{-85}<6\cdot10^{-8}.
\end{aligned}
$$

For the three Gram sums use windows $u, Hu,(Qu,Pu)$ with norms at most $1.01,2,1.21$ and order-one norms at most $1.21,6,3$ (use $QHQ+PHP=H^2+2$). By the generator bound each sum changes by less than $.003$ including tails: the finite cost is at most $4000\sqrt2\cdot70\cdot12\epsilon$. They start below $8\cdot10^{-12},32,6$ respectively, using the error from identity for the first sum. This preserves the page 5 synthesis and Gram inverse estimates.
