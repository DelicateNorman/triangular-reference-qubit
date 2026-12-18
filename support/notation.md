# Displacement arrays and forms

Index shifts by $p=(i,j)\in\mathbb Z^2$. Set $z_p=i+\omega j$, $W_p=W_{t z_p}$ (using the index as subscript), $x_p=t^2|z_p|^2$. Use $\langle\cdot,\cdot\rangle$ linear on the right. Let $|\cdot|$ be the $\ell^2$ norm, $\|\cdot\|$ the oscillator norm, and $\|v\|_1=\|H^{1/2}v\|$. For lists of columns use the sum of squared norms. Define
$$
 V(b)=\sum_p b_p W_p,\qquad U_v b=V(b)v,\qquad
 \Gamma(v,w)_p=\sum_i\langle W_pv_i,w_i\rangle,\quad
 f(v)=\Gamma(v,v).
$$
Here $i$ ranges over columns. Write $e_0$ for the array supported at the origin with value one. A normalized column list gives a feasible density by summing its outer products if $f(v)=e_0$.

Let $Y$ be the real Hilbert space of real square-summable arrays invariant under the rotations by $\pi/3$ and reflection of the lattice and zero at the origin. Use $V(b)$ on each column. For $b\in Y$ it is Hermitian and commutes with complex conjugation in the number basis and the number rotation by $\pi/3$. Thus it preserves the six sectors of levels modulo six. For any single real column in a sector, $f$ has the same symmetries, **without** necessarily vanishing at the origin. Indeed opposite shifts are related by parity, giving reality, and reflection conjugates the number matrix. The same holds for a list of such columns in any sectors.

## Two useful identities

Write $R_1=Q=(a+a^\dagger)/\sqrt2$, $R_2=P=(a-a^\dagger)/(i\sqrt2)$. Then $Q^2+P^2=H$. Conjugation shifts $(Q,P)$ by $\sqrt2\,t(\Re z_p,\Im z_p)$, so
$$
 (HW_p+W_pH)/2=\sum_j R_jW_pR_j+x_p W_p. \tag{1}
$$
On orbit columns the Gram matrix $U_v^*U_v$ has entries of modulus $|f(v)_{p-q}|$ by the Weyl product, with diagonal $\|v\|^2$. Thus
$$
 \|U_v^*U_v-I\|\le |f(v)-e_0|_{\ell^1},
 \qquad \|U_v\|^2\le |f(v)|_{\ell^1}.
$$
These follow by row and column sums on the full complex sequence space whenever the sums are finite.
