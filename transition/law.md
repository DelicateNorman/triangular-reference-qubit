# Linear loss of rank and quadratic photon saving

Use dots for derivatives in the mass in (4). At $(t_c,0)$ write $h=\dot w_0$ and $b=\dot d_0$. The first two equations give
$$
 A h+ U_w b=0,\qquad 2C_w h=-f(y).
$$
Taking the expectation of the derivative of the other eigen-equation gives
$$
 K=\dot G_0(t_c)=\langle f(y),b\rangle
 =2\langle h,A h\rangle>0 .
$$
Indeed $A$ is nonnegative there. Vanishing would put $h$ on the sector-zero line of $w$, making $f(y)$ proportional to $f(w)$ contrary to the nearest diagonal separation. This test involves the exact operator, not a floating spectral splitting.

## The endpoint expansion

For $t<t_c$ sufficiently close, $G_0=g(t)<0$ and $\dot G_p$ tends to $K$ as $(t,p)\to(t_c,0)$. There is a unique small positive root $p=p(t)$ by strict increase and the intermediate value theorem, with
$$
 p(t)\sim -g(t)/K\sim (g'(t_c)/K)(t_c-t).
$$
This is the smaller eigenvalue of the optimal density: the columns in (4) are orthogonal and contribute weights $1-p$ and $p$, and page 11 gives optimality at the root.

For fixed $t$, differentiating the two eigen-equations in the mass and taking their respective expectations yields
$$
 \langle f(w_p),\dot d_p\rangle=0,\qquad
 \langle f(y_p),\dot d_p\rangle=\dot G_p .
$$
Pair the moment equation with $\dot d_p$ to obtain $\dot d_p(0)=p\dot G_p$. The pure cost on page 10 and the two-component cost at the root thus satisfy
$$
 m_1-m_2=\tfrac12\int_0^{p(t)} q\,\dot G_q(t)\,dq
 \sim \frac{K}{4}p(t)^2 .
$$
Here $H=2N+1$ accounts for the factor $1/2$. In the original area variable the linear coefficient of the smaller eigenvalue is $L=t_c g'(t_c)/(2\delta_c K)$ and the quadratic coefficient of the photon saving is $K L^2/4$. These are strictly positive. No second derivative in the area parameter is needed.
