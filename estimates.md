# Estimates for all the constraints

We adapt the [correlation estimates](https://github.com/DelicateNorman/pc-90240-interval/blob/d1b0c0dc33a1328a49a70da840300f088dcde91e/corr.md) in our [#2679](https://github.com/OpenRSI-Foundation/physics-commons/issues/2679), with different constants and two columns. We need
$$
 |\Gamma(v,w)|\le8\|v\|_1\|w\|_1,\quad
 |D\Gamma(v,w)|\le160\|v\|_2\|w\|_2,\quad
 \|U_v\|\le4\|v\|_2.
$$

For one column write $F_v(z)=|\langle W_z 0,v\rangle|$ where $0$ denotes the vacuum. Use $d\nu=d^2z/\pi$. The coefficients of the displaced vacuum are $e^{-|z|^2/2}z^n/\sqrt{n!}$. Angular integration gives $\|F_v\|_{L^2(d\nu)}=\|v\|$. With weight $(1+|z|^2)^{1/2}$ or $1+|z|^2$ the squared norm has diagonal entries $n+2$ or $n^2+5n+5$, bounded by $2(2n+1)$ or $5(2n+1)^2$.

Resolve the inner product and split the plane into cells. At each base point of one cell use sequence correlation of $F_v(z+\lambda_j)$ with $F_w(z+\lambda_{j+p})$. With $B_j=1+|z+\lambda_j|^2$, one has $\sum B_j^{-2}\le9/.9^2<16$: integrate $(1+|y|^2)^{-2}$ on the disjoint radius-$.9$ disks, where $1+|y|^2\le3B_j$. Sequence Young with exponents $(4/3,4/3)$, Hölder and then Cauchy–Schwarz in the cell give the first bound: $\|a\|_{4/3}\le2\|\sqrt B a\|_2$ in sequence norms, then $2^2(\sqrt2)^2=8$. For the second use $D_p\le4(B_j+B_{j+p})$ and $(2,1)$ or $(1,2)$, weighting the $\ell^2$ factor explicitly and bounding the $\ell^1$ factor by four times its weighted $\ell^2$ norm. This costs $4\cdot 2\cdot4\cdot(\sqrt5)^2=160$.

The synthesis Gram matrix for a normalized coherent vector has absolute row sum at most $1+6e^{-h/2}+\sum_{l\ge2}6l e^{-3hl^2/8}<3$. Integrating coherent synthesis against the coherent coefficients gives the third bound since $\int F_v d\nu\le\sqrt5\|v\|_2$. Combine columns by Cauchy–Schwarz. In particular $V(c)$ has relative form norm at most $8|c|$ against $H$. All three maps act continuously in $\delta$ on fixed inputs by approximation with finite number vectors or finite arrays.
