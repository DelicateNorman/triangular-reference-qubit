# Differentiated interpolation bounds

Use the Chebyshev interpolant of degree below $M$ separately on the two residual **vectors** and on the retained moment entries of $f_t(u)-e_0$. Its norm is below four times the node bound (A, p. 12; rechecked here). Its $t$ derivative has norm at most another $(M-1)^2/.00705$ times this upper bound by Markov's polynomial inequality. Apply scalar results after arbitrary real norm-one tests in the relevant space.

For a trial polynomial $p$ use $\widehat p(X)=\sum_j |p_j|(1+X)^j$ as a Taylor majorant in local increments of $s$. Write $U$ for the sum over a column. For a displacement at $tz$ set
$$
 J_z(X)=\exp(2\sqrt{P+M+1}\,|z|\cdot.00705 X) .
$$
As in A, p. 13, each differentiation applies a generator raising the level by at most one, giving this bound through order $M+1$. Use
$$
 Y=U\sum_{p\ne0}\widehat c_p J_{z_p}
 \quad\text{or}\quad
 Y=(1+3L(L-1))U^2 J_{L-1}
$$
respectively. The other polynomial terms have degree below $M$.

## Remainders

Let $Y_j=[X^j]Y$. For the interpolation error and its $t$ derivative the bounds are
$$
 2^{1-M}Y_M,\qquad
 \frac{2^{1-M}}{.00705}\,(M^2 Y_M+Y_{M+1}).
$$
Indeed the error is the monic nodal polynomial times the divided difference at the nodes and the new point. Its two factors have absolute bounds $2^{1-M},Y_M$ respectively. The polynomial derivative costs at most $M^2$ by Markov. Differentiating the last argument of the divided difference repeats that argument in an order-$(M+1)$ difference, bounded by the supremum of the next derivative divided by $(M+1)!$. This follows from the recursion by taking a limit, also at the nodes.

[uniform.py](uniform.py) checks values below $10^{-17}$ and derivatives below $10^{-12}$. For the weighted moment test only the value is needed: multiply the error by $5L^2$ and the node bound by another 1.014 for changes of $t^2$. These bounds, the interpolation factors and page 14 give the residuals and derivatives on page 3. The moment derivative is needed in the ordinary sequence norm only.

See [verification notes](checks.md) for separate calculations. This concludes the proof.
