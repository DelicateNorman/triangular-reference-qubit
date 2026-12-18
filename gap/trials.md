# Continuous trials for the upper bound

In strip $i=0,\ldots,7$ put
$$
 t=\sqrt\delta=1+.006(2i+1+s),\qquad -1\le s\le1.
$$
The strips cover $1\le t\le1.096>\sqrt{6/5}$. Array $i$ in [columns.json](columns.json) gives ten rows of 68 integers. Divide by $10^{16}$ and use the rows as coefficients in ascending powers of $s$. The first 34 outputs are column zero at levels $6j$ and the next 34 column one at levels $6j+1$, $0\le j\le33$. All other entries vanish. Either trial at a common endpoint suffices.

[Strips check](strips.py) bounds the sum of the absolute polynomial coefficients across all levels by two. For the polynomials $F_0,E$ on page 6 it checks $|F_0-1|<10^{-8}$, $E<.24$ and $(t^2 E)'<0$ in $s$ by bounding all nonconstant terms absolutely. Evaluating at the left endpoint of every intersection with a page 3 interval gives $\delta E<A(U-.00004)$ there and therefore throughout that intersection.

## Computing overlaps

Write $x=h t^2 d_p$. For a level pair $j+d,j$ in the same column the entry in row $j+d$ is, by normal ordering,
$$
 e^{-x/2}\lambda_p^d\sqrt{j!(j+d)!}
 \sum_{k=0}^j \frac{(-x)^k}{k!(d+k)!(j-k)!}.
$$
For $d>0$ include both orders by taking twice the real part since $6\mid d$. [upper.py](upper.py) sums the products of level coefficients at each offset, using convolution with $1/j!$ to form this polynomial. Rotation and conjugation give identical real moments on each orbit.

On shell $\ell=\max(|i'|,|j'|,|i'+j'|)$ for $p=(i',j')$, there are $6\ell$ points when $\ell>0$, with $q_\ell=2.7\ell^2<x$ and $|\lambda_p|<3\ell$. Through shell 22 sum on the $i'\ge j'\ge0$ chamber with orbit multiplicities. For $\ell\ge23$ take $P=199$. The tail of $e+w$ is bounded by summing
$$
 6\ell\cdot4(1+3\ell)e^{-q_\ell/2+P^2/q_\ell}q_\ell^P/P! .
$$
Indeed $q_\ell>2P$: in the last term $k=j$ both Poisson amplitudes increase up to $P$, and their majorant decreases in $x$. Terms $b$ steps back cost at most $(P^2/x)^b/b!$ relative to the last. The factor four covers coefficient products. Successive ratios are below $1/2$ by $(2P+2)/\ell-2.7(2\ell+1)/2<-\log2$. Twice the first bound is below $10^{-22}$.
