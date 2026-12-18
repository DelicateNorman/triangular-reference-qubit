# A supporting operator for two columns

Work near $\delta=1$, taking $1\le\delta\le1.01$ initially. Write
$\lambda_p=\sqrt{h\delta}(i+\omega j)$ for $p=(i,j)$, $\omega=e^{i\pi/3}$, $W_p=W_{\lambda_p}$ and $D_p=1+2|\lambda_p|^2$. Inner products are linear on the right. Use $\|u\|_s=\|H^{s/2}u\|$ and unadorned Hilbert norm $\|u\|$, summing squares for pairs of vectors. Use $|\cdot|$ for sequence $\ell^2$ norm.

For a pair $w=(w_0,w_1)$ define
$$
 \Gamma(v,w)_p=\sum_i\langle W_p v_i,w_i\rangle,\quad
 U_v c=\sum_p c_p W_p v,\quad
 V(c)=\sum_p c_p W_p .
$$
Operators act on both columns separately. A pair with $\Gamma(w,w)=e_0$ (unit array at the origin) gives a feasible density $\rho_w=\sum |w_i\rangle\langle w_i|$.

Let $Y$ be the real Hilbert space of real square-summable arrays invariant under all rotations and reflections of the triangular lattice. In the real space $X$, column $i$ has real coefficients only in number levels $i\bmod6$, for $i=0,1$. Use $X_2=X\cap\operatorname{Dom}H$, $Y_2=\{b\in Y:|Db|<\infty\}$. For $v\in X_2$, $U_v:Y\to X$ by covariance under number rotations and conjugation. The quadratic map $\Gamma(v,v)$ is in $Y_2$: each column has definite parity so opposite displacements have equal, hence real, expectations. The real adjoint $U_v^*$ on $X$ is the real projection of the analysis coefficients onto $Y$, and is the derivative of $\Gamma(v,v)/2$ there.

**Strategy.** Find $w\in X_2$ and $c\in Y$ with
$$
 \Gamma(w,w)=e_0,\qquad (H+V(c))w=0.
$$
We will prove separately that $H+V(c)$ is nonnegative on the whole oscillator space, not only on $X$. Its constant potential coefficient then supplies a lower bound for arbitrary reference dimension. A two-dimensional kernel alone will not show uniqueness; we also need the off-diagonal displacement tests.
