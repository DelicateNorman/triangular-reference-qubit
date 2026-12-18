# Tail and low-dimensional checks

The program sums through shell 36, where shell index is $l=\max(|i|,|j|,|i+j|)$. For $l\ge37$ put $q=3hl^2/4$, $b=3hl^2$ so $q\le x\le b$. With $n_*=517$, a simultaneous bound per shell for each needed absolute sum (and hence for the weighted sequence norm tail) is
$$
 6l\cdot100(1+2b)^2
 \exp(-q/2+n_*^2/q)\ q^{n_*}/n_*! .
$$
Indeed the leading absolute term in the normal-order sum, $a=n$, is bounded using $e^{-x/2}x^{n_*}/n_*!$ since $q>2n_*$. Terms $j$ steps back cost at most $(n_*^2/x)^j/j!$ relative to it. The absolute sum of all trial coefficients is below ten. The factor $(1+2b)^2$ covers the weights for $J$, $G-xF$ and $DF$. The first bound doubled is below $10^{-90}$, and successive ratios are at most $\exp((2n_*+5)/l-3h(2l+1)/8)<1/2$.

## A separate projection calculation

[projections.py](projections.py) uses 1536-bit balls with $|n\rangle$ represented by $Z^n/\sqrt{n!}$. Normal ordering and taking adjoints give
$$
 \langle f,W_z g\rangle=e^{-|z|^2/2}\sum_j j!
 \overline{[Z^j] f(Z+\bar z)}[Z^j] g(Z-\bar z).
$$
This checks six sample joint moments. At $z=\sqrt h$ it gives diagonal entries $d_i$ for $g_i$ in $(.11,.12)$ and $(-.52,-.51)$ respectively, and cross entry of modulus greater than $.15$. Testing $C$ at zero and the first six points gives the real matrix with columns
$\|u_i\|(1,\sqrt6 d_i)^\top$. Its absolute determinant divided by its Frobenius norm is greater than $.5$, proving the required lower singular bound. For level two enumerate in $[-15,15]^2$ (each coordinate squared is at most $4\cdot91/3$ on the potential support) and use $e^{-x/2}(1-2x+x^2/2)$.

The trial has finite Hermite support. Its correlations with polynomial weights have uniform Gaussian tails locally in $\delta$, giving continuity of the Gram bounds and residual estimates. The critical signed convolution is used only at $\delta=1$.
