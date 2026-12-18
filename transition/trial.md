# Uniform inputs to the proof

The verification section below establishes the following bounds on $I$. Use finite real columns $u,v$ in sectors 0,1 respectively, a finite $c\in Y$, and a real number $\beta$, all polynomial in $t$. Write $S=A_t(c)$ and $e_0$ for the array supported at zero with value one. Primes are total $t$ derivatives; partial derivatives of arrays hold the inputs fixed.

**Geometry.** Each squared norm differs from one by less than $10^{-10}$ and each bottom coefficient exceeds .99. We have
$$
 \begin{aligned}
 \|u\|_2&<2.2,&\|v\|_2&<4,&\|u'\|_2&<8,&\|u'\|,\|v'\|&<1,\\
 |c|&<3,&|c'|&<8,&|c|_{\ell^1}&<8.3,&
 |\beta|&<.14,\quad 8<\beta'<11 .
 \end{aligned}
$$
Also $\|U_v\|<2.3$, $\|U_{Hu}\|<23$ and the stacked synthesis of $Qu,Pu$ has norm below 7.

**Residuals.** Set
$$
 R_0=Su,\quad R_1=(S-\beta)v,\quad B=(f_t(u)-e_0)/2 .
$$
For both sector indices,
$$
 \begin{aligned}
 \|R_i\|&<4.1\cdot10^{-9},& \|R_i'\|&<.0009,\\
 2|B|&<8.1\cdot10^{-11},&2|xB|&<2.1\cdot10^{-8},
 &|B'|&<9\cdot10^{-6}.
 \end{aligned}
$$
In particular $\|U_u\|\le1.01$ and $\|(C_u U_u)^{-1}\|\le1.01$. Indeed $|2DB|<4.3\cdot10^{-8}$ and $|D^{-1}|<2$ by the shell count in A. The Gram error has absolute row and column sums bounded by $|2B|_{\ell^1}<10^{-7}$, also before compression.

## Norms for the linear problem

For a correction $(\xi,b)\in X_2\times Y$ use $\max(\|\xi\|_2,|b|)$. For data $(q,e)\in X\times Y_2$ use
$$
 \rho=\|q\|+|De|+64|e|.
$$
These norms will allow a strong inverse bound and a separate estimate of the weak response to radial motion.
