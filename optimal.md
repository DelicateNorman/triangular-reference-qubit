# Optimality and uniqueness

For a feasible density of finite energy the expectation of $V(c)$ is $c_0$. This holds for finite sums containing the origin; convergence follows by bounding the error on each spectral vector by eight times the coefficient tail norm times its $H$ expectation, then summing with the spectral weights. Hence
$$
 1+2\operatorname{Tr}(N\rho)\ge -c_0 .
$$
Equality holds for $\rho_w$. Nonnegativity forces every eigenvector of any optimizer with positive eigenvalue into the form kernel.

Write $x_i=w_i/\|w_i\|$. These are orthogonal and $\|x_i-g_i\|\le 2R/.42$. The two diagonal matrix elements of $W_{\sqrt{h\delta}}$ in this basis are distinct, and the $(0,1)$ entry is nonzero. Indeed use pages 7–8: the total error from displacement and normalization is at most $10^{-8}+4R/.42<.0001$.

On rotating this displacement by $k\pi/3$ the diagonal entries stay constant and the two off-diagonal entries are multiplied by $\omega^{\pm k}$. All six expectations must vanish. The constant Fourier coefficient and trace one fix the two diagonal weights, and a first harmonic forces the off-diagonal density entry to vanish, by Hermiticity and the nonzero matrix element. This proves uniqueness, with rank exactly two. By attainment this is a strict advantage over rank one.

## At the critical area

The odd weight differs from $\|u_1\|^2\in(.18736955,.18736956)$ by at most $.88R+R^2$. Since $\|u\|<1.01$ by the origin test, expansion around $u$ gives
$$
\begin{aligned}
 |1+2m_\infty(1)-E|&=|\langle w,Sw\rangle|\\
 &\le 7.2\cdot10^{-12}(1.01+2R)+6.62R^2.
\end{aligned}
$$
Here the pair expectation of the nonconstant trial potential vanishes by exact feasibility. With page 5 this yields the claimed photon bracket.
