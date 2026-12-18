# The node calculations

[scan.py](scan.py) uses [nodes.py](nodes.py) at the $M$ zeros of the Chebyshev polynomial $T_M$ on each strip. Summing over shells $\ell<L$, put $f_i'=f(w_i)$ and $f_*'=(1-r)f_0'+rf_1'$. Use $S_i'$ with the raw energies $E,F$.

| Strips (zero based) | $n$ | $K$ | $L$ | $M$ | Ball precision |
|---|---:|---:|---:|---:|---:|
| 0 to 7 | 44 | 43 | 26 | 48 | 928 bits |
| 8 to 12 | 36 | 31 | 24 | 42 | 768 bits |
| 13 to 24 | 28 | 22 | 21 | 40 | 640 bits |

At all 1,074 nodes the following bounds hold, with absolute sums indicated separately:
$$
 \begin{aligned}
 |\langle w_i,S_i'w_i\rangle|&<2\cdot10^{-10},&
 \|S_i'w_i\|&<4\cdot10^{-6},\\
 |f_*'-e_0|&<2\cdot10^{-7},&
 |xf_*'|&<5\cdot10^{-5},\\
 |x(f_1'-f_0')|&<9,&
 |f_i'|_{\ell^1}&<6 .
 \end{aligned}
$$
The two operator tests use the **entire** oscillator. Here are the formulas, adapting the [earlier single-column computation](https://github.com/DelicateNorman/pc-90240-sparse/blob/f0278551315df77daa3213208db807d42b224ad1/bridge/nodes.md). For $\lambda=t z_p$ and $x=|\lambda|^2$ the radial and angular factors combine in entry $(j+d,j)$ as
$$
 e^{-x/2}\lambda^d\sqrt{j!(j+d)!}
 \sum_{a=0}^j\frac{(-x)^a}{a!(d+a)!(j-a)!},
 \qquad d\ge0 ,
$$
by normal ordering. Only $6\mid d$ occurs within a sector. Add the conjugate entry for positive offsets. For fixed offset the code forms the sum over $j$ by convolution of reversed weighted coefficient products with $1/j!$, and evaluates the resulting polynomial times the real angular factor using $\omega^2=\omega-1$.

For a raw column $w$ let $f=f(w)$ and $G_p=\Re\langle Hw,W_pw\rangle$, given by weighting entries above by $2j+d+1$. Indeed the two orders are conjugate and the real part averages the two levels. The energy test at scalar $e$ uses $\langle w,(H-e)w\rangle+\sum c_pf_p$.
