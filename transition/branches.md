# Two exact lines and one signed gap

The symmetric quadratic remainder of the sector-zero system is
$(V_t(b)\xi,f_t(\xi)/2)$. Its bilinear norm is at most
$4+(20+64\cdot3.25)/2=118$ by (1) and A. Thus when $(a,b_0)$ lies within $3\cdot10^{-6}$ of $(u,c)$, the inverse of $L_t(a,b_0)$ exists by a Neumann series, and satisfies
$$
 \max(\|\xi\|_2,|b|)\le72\rho,\qquad \|\xi\|\le \rho .
 \tag{2}
$$
Indeed $68\cdot236\cdot3\cdot10^{-6}<.049$. The weaker Hilbert norm bound follows using $.72$ in the outermost inverse.

Correct the trial by applying the trial inverse to the negative of $(R_0,B)$ and of the quadratic remainder. The data norm of $(R_0,B)$ is below $2.8\cdot10^{-8}$. With $a_*=2.1\cdot10^{-6}$,
$$
 68(2.8\cdot10^{-8}+118a_*^2)<a_*,\qquad 68\cdot236a_*<.04.
$$
Contraction gives $w\in X_2$, $d\in Y$ satisfying
$$
 A_t(d)w=0,\quad f_t(w)=e_0,\qquad \|w-u\|_2,\, |d-c|\le a_* .
$$
They are continuous in these norms: the blocks are continuous on fixed inputs by approximation, their bounded inverses likewise by the inverse identity, and the iterates converge uniformly.

## The second line

Let $A=A_t(d)$. On the complement of level $i$ in sector $i=0,1$ one has $A\ge.35H$ by $H\ge13$, $|c|_{\ell^1}<8.3$ and A's relative form estimate. Thus zero is the simple lowest eigenvalue in sector zero. In sector one
$$
 \|(A-\beta)v\|\le4.1\cdot10^{-9}+2.3a_*<5\cdot10^{-6}.
$$
There is a simple lowest eigenvalue $g$ with $|g-\beta|<6\cdot10^{-6}$. The second eigenvalue is at least $.35\cdot15$, so the normalized real eigenvector $y$ of the first, oriented toward $v$, has $\|y-v\|<2\cdot10^{-6}$ by spectral projection and the norm test. Moreover $\|y-v\|_2<.00004$: subtract the equations, paying at most $(8.3+.15)\|y-v\|+4a_*\|y-v\|_2+5\cdot10^{-6}+6\cdot10^{-6}\|v\|$.
