# Enclosing the zero

Here we use a second, longer trial at the single point
$$
 t_0=2.1325856593343 .
$$
Keep the pure branch and its sign test unchanged. In [point.json](point.json) the two raw columns $\hat u,\hat v$ use 110 levels each in their sectors and the potential coefficients use squared lattice indices through 112. The same convention as the uniform fit gives $\hat c,\hat\beta$. The [point check](locate.py) yields
$$
 \begin{gathered}
 \|\hat u-u\|_2,\ \|\hat v-v\|_2,\ |\hat c-c| <2\cdot10^{-9},
 \qquad |\hat\beta|<3\cdot10^{-13},\\
 \|A_{t_0}(\hat c)\hat u\|<10^{-13},\qquad
 \|(A_{t_0}(\hat c)-\hat\beta)\hat v\|<2\cdot10^{-13},\\
 |f(\hat u)-e_0|<1.1\cdot10^{-14}+10^{-40},
 \quad |x f(\hat u)|<7\cdot10^{-13}+10^{-40},
 \qquad |f(\hat v)|_{\ell^1}<5 .
 \end{gathered}
$$
For the last bound use the displayed result of the calculation (below 4.57 before the tail). Thus the data norm of $\mathcal F_{t_0}(\hat u,\hat c)$ is below $1.16\cdot10^{-12}$. Subtracting from the exact system, the inverse (2) at the midpoint gives $|d-\hat c|<8.4\cdot10^{-11}$. The sector-one residual of $\hat v$ against the true operator now implies
$$
 |g(t_0)|<3\cdot10^{-13}+2(2\cdot10^{-13}+2.24\cdot8.4\cdot10^{-11})
 <4\cdot10^{-10}
$$
since $\|\hat v\|>1/2$ and only one eigenvalue can lie this close to zero.

Let $t_-,t_+$ correspond to the two decimal bounds in the theorem. Direct interval arithmetic gives
$$
 5(t_0-t_-)>4\cdot10^{-10},\qquad
 5(t_+-t_0)>4\cdot10^{-10}.
$$
By strict slope, $g(t_-)<0<g(t_+)$. Its unique zero $t_c$ gives $\delta_c=t_c^2\sqrt3/(2\pi)$, with rank one at the endpoint by page 6. Together with A this proves the global rank statement.
