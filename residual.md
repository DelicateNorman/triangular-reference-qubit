# Verifying the full residual

The calculations in [ball.py](ball.py) use 2304-bit real and complex balls. At $\delta=1$ the product of shifts indexed by $p,q$ is $(-1)^{\det(p,q)}W_{p+q}$. Write $F_p,G_p,J_p$ for the autocorrelation of the pair $u$, the average of the two correlations with $H$ on one side, and the correlation with $H$ on both sides. These are real by parity and averaging, and invariant under the triangular symmetries.

For $x=|\lambda_p|^2$, the matrix entry in row $n+d$, column $n$, $d\ge0$, is
$$
 e^{-x/2}\lambda_p^d\sqrt{n!(n+d)!}
 \sum_{a=0}^{n}\frac{(-x)^a}{a!(a+d)!(n-a)!}.
$$
This follows by normal ordering $W$ into raising and lowering exponentials. Only multiples of six occur as offsets; add the conjugate entry for $d>0$. For $G,J$ weight the summand additionally by $2n+d+1$ or $(2n+1)(2n+2d+1)$ respectively. For each offset the program convolves the reversed weighted products of coefficients (including the square root factors) with $1/j!$, implementing the $1/(n-a)!$ sum.

If $b=c^0*c^0$ with the **signed** product above, then
$$
 \|Su\|^2=J_0+2\sum c_p^0 G_p+\sum b_p F_p .
$$
The convolution is formed before evaluating its expectation. It is supported within the first 36 shells since the potential uses squared lattice indices at most 91 and shell number is at most $2\sqrt{91/3}$ there. The squared norm includes all omitted number levels.

For a synthesis Gram matrix use the absolute row and column sums. The absolute row sum for the Gram error from identity for $u$ is bounded by $\sum |F_p-(e_0)_p|<8\cdot10^{-12}$, including the diagonal error. This bounds $\|CU-I\|$ by compression, even though the input is only approximately normalized. For $Hu$ use $\sum |J_p|<36$. For the two stacked derivative windows use $\sum |G_p-xF_p|<9$, by
$$
 HW_p+W_pH=2(QW_pQ+PW_pP)+2xW_p.
$$
