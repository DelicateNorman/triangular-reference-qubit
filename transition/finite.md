# Finite certificate for the uniform trial

[trial.json](trial.json) encodes the parameter $s\in[-1,1]$ with $t=2.13945+.00705s$. Its first two integers are the endpoints in $t$ times $10^{13}$. The next fields are $n=68$, $K=67$, and **false** for a pure trial. The last field is a matrix of integers. Divide by $10^{18}$ and take successive rows as coefficients of $s^0,\ldots,s^{12}$.

The first and second groups of $n$ polynomials give $u$ at levels $6j$ and $v$ at levels $6j+1$ respectively, $0\le j<n$. Next come the orbit coefficients **per point** for $1\le i^2+ij+j^2\le K$, in the chamber $i\ge j\ge0$, sorted by squared length then $(i,j)$. The last three entries are zero, $E,F$. Use the orbit coefficients with origin $-E$ for $c$, and $\beta=F-E$. The format of [point.json](point.json) is the same with equal endpoints, $n=110$, $K=112$, one row and denominator $10^{21}$.

[uniform.py](uniform.py) checks the geometry on page 3 by sums of absolute polynomial coefficients, separating constant terms for lower bounds. The syntheses of $Hu$ and the quadratures use A, pp. 3 and 10. The slope bounds from coefficients alone are $8.959<\beta'<9.912$. The values at $\delta=1.2535,1.27$ have opposite signs and magnitudes above .001.

## Node checks

[scan.py](scan.py) uses A's [node evaluator](../support/nodes.py) at $M=40$ Chebyshev roots with 1664-bit balls. Keep shells $\ell<L=28$ in the moment arrays. On each node the inequalities tested include
$$
 \|R_i\|<10^{-9},\quad |2B|<2\cdot10^{-11},\quad
 |2xB|<5\cdot10^{-9},\quad |f_t(v)|_{\ell^1}<5 .
$$
The residual norms are **uncompressed** by squaring with the signed Weyl product, as in A, pp. 11–12. All shift sums in that calculation are in the retained shells. For the central point use the same formulas with $L=35$ and 2560 bits. Polynomial normal ordering and orbit multiplicities are detailed in A. No precision or convergence property of the trial-fitting method is used.
