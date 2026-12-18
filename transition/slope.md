# A strict slope margin

For the limiting test vectors of page 7, $|f(y)|\le2.4$ since $\|U_y\|\le2.3+4\cdot.00004$. By A's anticommutator,
$$
 |Df(y)|\le2.4+2(2.4\cdot4.01+.65\cdot6\cdot4.01^2).
$$
Thus the test data norm is below 302, $\|h\|\le302$ and $\|h\|_2,|p|\le21744$ by (2). With $a_*=2.1\cdot10^{-6}$, the common limit of $\langle e,\nabla b\rangle$ has absolute value at most
$$
 \begin{aligned}
 &302(.0009+2\cdot4\cdot8a_*)\\
 &+21744\left[4a_*(3+2.21)+9\cdot10^{-6}+4a_*(2.21+1)\right]<2.2 .
 \end{aligned}
$$
In the first line the last two terms from the first-component linearization are $V_t(b)u'$ and $V_t(c')\sigma$. The parameter difference in the first component costs $4a_*(3+2.21)\|h\|_2$ by (1), expanding $d=c+b,\ w=u+\sigma$. The last two terms inside the brackets bound the second residual derivative and both the parameter and input changes of the second equation, using $\|u'\|<1$.

## From the multiplier to the eigenvalue

The Rayleigh principle bounds $\nabla g$ between the divided differences of $A_s(d_s)-A_t(d_t)$ tested on $y_t$ and $y_s$, with order reversed for negative increments. Expand as $V_s(\nabla d)+\partial_{s,t}V(d_t)$. For either test the result in the limit is
$$
 g'=\langle f_t(y),c'\rangle+\langle\partial_t f_t(y),d\rangle
 +\lim_{s\to t}\langle e,\nabla b\rangle .
$$
For the fixed test $y_t$ use $e=f_s(y_t)$ in (3), also converging in $Y_2$. This proves continuous differentiability.

Replacing $y,d$ in the first two pairings by $v,c$ costs below .02 by (1), the page 5 bounds and $|c'|<8$. Their new sum equals
$$
 \beta'\|v\|^2+\langle v,R_1'\rangle-\langle v',R_1\rangle
$$
by differentiation of the second trial residual. Its difference from $\beta'$ is below .001. This proves the claimed slope estimates.
