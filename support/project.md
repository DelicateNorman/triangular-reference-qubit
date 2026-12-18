# How close is the ground mixture?

For completeness the derivative rule follows by testing first on any ground vector, then using a unit minimizing vector for the displaced parameter. As the perturbation goes to zero these vectors are bounded in form norm by (2), hence subsequentially strongly convergent in Hilbert norm. Their limiting energy for the unperturbed operator equals the ground energy: boundedness of the added form gives convergence of the energies, and lower semicontinuity identifies the limit as a ground vector. Convergence is then strong in form norm by equivalence with a strictly positive shift of the operator form. Thus the reverse derivative bound follows too. Cross terms between sectors vanish in these tests.

## Projection and energy

Write $w=A+\xi$ with $A=(a_0u_0,a_1u_1)$ the orthogonal projections onto the two trial lines in their respective sectors. Put
$$
 z=\|\xi\|_1,\qquad l=\|\xi\|,\qquad k=|a_1|^2.
$$
Then $l\le z/3.5$, $\|A\|^2=1-l^2$. Using (3) in the energy and bounding the cross terms against $S_i u_i$ gives
$$
 .30 z^2-4\cdot10^{-5}z/3.5-10^{-9}+\Delta k+\tau|b|^2
 \le\epsilon\le 2.6\cdot10^{-8}.
$$
Therefore
$$
 z<.00033,\qquad l<.000095,\qquad
 \Delta k+\tau|b|^2<3\cdot10^{-8},\qquad \tau|b|<1.2\cdot10^{-6}.
$$
For the last bound use either $\tau=0$ or $|b|=R$.

## Controlling the mixture weights

We claim $|k-r|<.00020$. If $\Delta>.2$, this follows already from $r=0$. Otherwise $d>1$. The identity
$$
 f(A)= f_*+(k-r)(f_1-f_0)-l^2 f_0
$$
tested at the nearest displacement first gives
$$
 |k-r|\le\sqrt6\big(1.2\cdot10^{-6}+10^{-6}+2l+2l^2\big)<.0005 .
$$
Here each cross moment against $\xi$ costs at most $l$. In either case the absolute-sum difference of $f(A)$ from $e_0$ is at most $.0001+50\cdot.0005+25l^2$. Consequently for all complex arrays $a$,
$$
 .98|a|\le\|U_A a\|\le1.02|a|. \tag{4}
$$
