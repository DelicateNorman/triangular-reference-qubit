# The finite certificate at the critical area

Read [trial.json](trial.json). The arrays `u`, `v` divided by $10^{17}$ give the two columns of $u$ at levels $6n,6n+1$ respectively, starting at $n=0$. A triple $(i,j,x)$ in `potential` gives coefficient $x/10^{17}$ to every point in the orbit of $(i,j)$. The constant coefficient is $-E$ using the integer field `E` divided by $10^{17}$. Call the array $c^0$ and put
$$
 S=H+V(c^0),\quad U=U_u,\quad C=U^*,\quad
 \mathcal R(v,e)=\|v\|+|De|+100|e|.
$$
Write $P_0$ for the projection onto the two column lines (in the pair space, one line per column); the corresponding complex two-plane in a single oscillator will be denoted by $P_{\rm osc}$. Put $g_i=u_i/\|u_i\|$.

The following bounds are for $\delta=1$. The [outputs](check_output.txt) and next two pages explain their verification.
$$
\begin{gathered}
 1.4592174387792<E<1.4592174387793,\qquad
 \sum_{p\ne0}|c_p^0|<4.16,\quad \|S-H\|<5.62,\\
 \|Su\|<7.2\cdot10^{-12},\qquad
 \mathcal R(Su,(\Gamma(u,u)-e_0)/2)<10^{-9},\\
 \|U\|,\ \|(CU)^{-1}\|<1.01,\quad \|U_{Hu}\|<6,\quad
 \left\|\binom{U_{Qu}}{U_{Pu}}\right\|<3 .
\end{gathered}
$$
Here $P$ in $Pu$ denotes momentum. Each column norm exceeds $.42$, $\|g_i\|_1<1.8$, $\langle i|g_i\rangle>.993$. Moreover
$$
 |Cx|>.5\|x\|\quad (0\ne x\in P_0X),\qquad
 \langle 2|S|2\rangle>3.76 .
$$
Page 8 gives the bounds used off center, including a larger residual allowance.
