# Other sectors and the six nearest tests

[sectors.py](sectors.py) treats sectors 2 through 5 and the nearest-shift tests separately. All checks here use 256-bit balls. For $i\ge j$ the radial matrix entry at $t z_p$ is the angular phase times
$$
 e^{-x_p/2}x_p^{(i-j)/2}\sqrt{j!/i!}\,L_j^{(i-j)}(x_p).
$$
This is the page 11 polynomial. Use the three-term Laguerre recurrence, and for the reversed radial entry multiply by $(-1)^{i-j}$. An orbit sum within a sector multiplies the radial entry by the orbit size times $\cos((i-j)\arg z_p)$.

## Spectral test

In sector $j$ test $.9H+V-E$ on the levels $j,j+6,j+12$. The norm of its $s$ derivative on this compression is at most
$$
 D=|E'|_*+\sum_p (|c_p'|_*+2\sqrt{18}\,t' |z_p|\, |c_p|_*) ,
$$
where stars denote absolute polynomial coefficient sums. This follows from the generator estimate on inputs through level 17. At the midpoints of six equal subintervals test that subtracting $2+D/6$ from the diagonal still gives positive pivots. This proves a lower bound of two on the compression. The omitted block is bounded below by $.9\cdot41-8.3$, and the cross block costs at most 7 in norm. As $2(.9\cdot41-8.3)>49$, the full operator is positive there, as required.

## First orbit

Evaluate at the midpoints of 20 equal subintervals with both columns truncated to ten entries. For either full raw column let $d$ bound its derivative norm by taking the Euclidean norm of the coefficient sums of entry derivatives; let $b$ similarly bound the tail norm. Use maxima over the two columns. The code also checks $\|w_i\|_1<2$. Each matrix element has error at most
$$
 (2.01d+2.84t')/20+2.01b+10^{-8}.
$$
Indeed the displacement generator costs at most $\sqrt2\,\|w_i\|_1$ by Cauchy–Schwarz on the two ladder operators; the last allowance covers normalization. Subtract these errors from the separation and the negative cross entry as appropriate. The alternative gap test on page 4 uses monotonicity within each pure strip.
