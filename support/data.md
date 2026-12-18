# Verification: what the integers mean

The remainder verifies page 4 and the extra interval claims of page 9. The proof uses [fixed integer data](data.json), not the accuracy or convergence of a numerical solver. [build.py](build.py) and [search.py](search.py) document how we found the trials. The directory guide gives all reproduction commands.

For a record $[A,B,n,K,\mathrm{mix},C]$ let
$$
 t=\frac{A+B+(B-A)s}{2\cdot10^{13}},\qquad -1\le s\le1 .
$$
The 25 intervals cover $[1.904,2.6]$ with neighboring endpoints equal. Divide all entries of $C$ by $10^{16}$ and take the rows in order as coefficients of $1,s,\ldots,s^{12}$. The resulting polynomials represent:

* $n$ coefficients of the raw first column $w_0$ at levels $6j$ and then $n$ of $w_1$ at levels $6j+1$ for $0\le j<n$ (notation local to this verification).
* One real $c_p$ per dihedral orbit with $0<i^2+ij+j^2\le K$, $p=(i,j)$ in $i\ge j\ge0$, sorted by squared length then by $(i,j)$. Use the value **per point**. All other coefficients, including at zero, vanish.
* The three scalars $r,E,F$. Take $E_0=E$ and $E_1=E$ for mixed trials, $E_1=F$ otherwise. Always normalize the columns, $u_i=w_i/\|w_i\|$.

[cover.py](cover.py) checks the following by absolute coefficient sums, using the constant term separately for lower bounds. Each raw column has absolute entry sum below two, squared norm within $10^{-10}$ of one, bottom coefficient above .9902, and $\|Hw_i\|<3.99$. To check stacked synthesis by (2), use the upper quadratic weight
$$
 2.1\,[mB(m-1)+(m+1)B(m+1)]
$$
on level $m$ by the two ladder terms; the resulting norm is below 10.5 before normalization.

The coefficient tests bound $|c|_{\ell^1}$ and the energies as on page 4. On mixed strips $r$ decreases from below .2 to a nonnegative value and $|F-E|<2\cdot10^{-12}$. Else $r=0$ and $F-E$ increases from a nonnegative value. No sign or equality claim for the true eigenvalue gap is made from this fitted crossing.
