# Uniform form and synthesis estimates

We use the coherent-state argument of [our earlier area-band proof, B3](https://github.com/DelicateNorman/pc-90240-sparse/blob/f0278551315df77daa3213208db807d42b224ad1/bridge/estimates.md) with constants adjusted to smaller $t$. Set $B(n)=(n^2+9n+17)/3$. On the new range
$$
 \|U_v\|^2\le2.1\sum_n B(n)|v_n|^2,\qquad
 |\Gamma(v,w)|\le .65\|(N+5)^{1/2}v\|\,\|(N+5)^{1/2}w\|. \tag{2}
$$
For columns sum norms squared. To see this, resolve in normalized coherent vectors $g_z=W_z|0\rangle$ with measure $d\nu=d^2z/\pi$. For $F_v(z)=|\langle g_z,v\rangle|$ the integral of $|z|^{2j}F_v^2$ has diagonal entries $(n+j)!/n!$ by Gaussian integration.

On shell $\ell=\max(|i|,|j|,|i+j|)\ge1$ there are $6\ell$ indices and $3\ell^2/4\le|z_p|^2\le\ell^2$. For any coherent vector the absolute Gram row sum is at most
$1+6e^{-1.8}+18e^{-5.4}<2.1$
by summing the tail from shell two with ratio below $1/3$ (nearest squared length exceeds 3.6). Integrate its synthesis operator and use Cauchy–Schwarz on $\int F_v$ with weight $3+|z|^2$, whose inverse square integrates to $1/3$. This gives the first estimate.

For the second, with $A(z)=4+|z|^2$, the lattice sum of $A^{-2}$ on a translated grid is maximal at zero by Poisson summation for a Gaussian integrated against $s e^{-4s}\,ds$. At zero it is below
$$
 1/16+6/(4+3.6)^2+1.5/2.7^2<.65^2
$$
since $\sum_{\ell\ge2}\ell^{-3}\le1/4$. Split the coherent integral into cells. The absolute correlation array is bounded entrywise by the integral over one cell of the discrete cross-correlation of the two sampled $F$ arrays, by displacement covariance. Young's inequality bounds its sequence norm by the product of their $\ell^{4/3}$ norms. Each is at most $\sqrt{.65}$ times its $\ell^2$ norm weighted by $\sqrt A$, by Hölder. Integrate with Cauchy–Schwarz to get (2).
