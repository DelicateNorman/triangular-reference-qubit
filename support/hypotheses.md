# Trial estimates used below

At each $t$ in the new interval we have a finite $c\in Y$, two unit real vectors $u_i$ of finite support in sectors $i=0,1$ and parameters
$$
 1<E_0<1.5,\qquad E_1=E_0+\Delta,\quad
 \Delta\ge0,\quad 0\le r\le.2,\quad r\Delta=0 .
$$
Write $V=V(c)$, $S_i=H+V-E_i$, $f_i=f(u_i)$, $f_*=(1-r)f_0+rf_1$ and $B$ as on page 3. The finite verification later in this note establishes:

1. $|c|_{\ell^1}<7$, $|c|_{\ell^1}+E_1<8.3$, $\langle i|u_i\rangle>.99$, $\|Hu_i\|<4$,
$$
 \|S_i u_i\|<2\cdot10^{-5},\qquad
 |\langle u_i,S_i u_i\rangle|<10^{-9}.
$$
The stacked synthesis of $R_1u_i,R_2u_i$ has norm below 11. Also $S_0\ge.1H$ on the sum of sectors 2 through 5.

2. The trial arrays satisfy
$$
 \begin{aligned}
 |f_i|_{\ell^1}&<25,& |f_*-e_0|_{\ell^1}&<.0001,\\
 |f_*-e_0|&<10^{-6},& |x f_*|&<.00025,\qquad |x(f_1-f_0)|<40 .
 \end{aligned}
$$
Products with $x$ are pointwise. In particular $|xf_0|<40$.

3. For the real nearest shift $W_t$, put
$$
 d=\sqrt6\left(\langle u_0,W_tu_0\rangle-\langle u_1,W_tu_1\rangle\right).
$$
Then $d>.45$, $|\langle u_0,W_tu_1\rangle|>.075$ and either $d>1$ or $\Delta>.2$.

## Domain of the perturbed operator

Let $b\in Y$, $|b|\le R=.025$. Write $D=V(b)$. From (2), $\|Dv\|\le4|b|\|Hv\|$ on $\operatorname{Dom}H$ and $|\langle v,Dv\rangle|\le.65|b|\langle v,(N+5)v\rangle$ on the form domain. Truncations converge in these respective bounds. The operator $H+V+D$ is self-adjoint on $\operatorname{Dom}H$ by relative boundedness with bound less than one. Its closed form has domain $\operatorname{Dom}\sqrt H$ and compact embedding into the Hilbert space, so its lowest energy is an eigenvalue.
