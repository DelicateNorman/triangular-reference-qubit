# Maximizing the lowest energy

Maximize the ground energy of $H+V+D$ over the closed radius-$R$ ball in $Y$. The ball is weakly compact, and the ground energy is weakly upper semicontinuous as an infimum of continuous affine functionals by (2). Denote a maximizer by $b$ and its energy by $\lambda=E_0+\epsilon$.

In sectors $i=0,1$ the orthogonal complement of $u_i$ in that sector has $H\ge12.6$ in form sense: at most $1-.99^2$ of the squared norm can be in level $i$, and the next level is six higher. There $S_i\ge(1-8.3/12.6)H\ge.30H$. At $b=0$, split off the two trial lines in their respective sectors. Completing a square against the residuals gives
$$
 -1.2\cdot10^{-9}< -10^{-9}-
 \frac{(2\cdot10^{-5})^2}{.30\cdot12.6}\le\epsilon
 \le10^{-9}+R\,10^{-6}=2.6\cdot10^{-8}.
$$
The upper bound tests against the trial mixture, since $b_0=0$. Sectors 2 through 5 have $S_0\ge.1H$; they cannot contain a ground state even after perturbation since $N+5\le1.4H$ there. On the two complements,
$$
 H+V+D-\lambda\ \ge\ .32H ,
$$
using $N+5\le(.5+4.5/12.6)H$. Thus the ground space has at most one line per sector 0 and 1. Its occupied sectors have real unit ground vectors by conjugation invariance.

## Optimality condition

There is a normalized list $w$ with columns equal to nonnegative multiples of those ground vectors (zero in an absent sector) such that
$$
 f(w)= e_0+\tau b,\qquad \tau\ge0,
 \qquad \tau=0\ \text{if }|b|<R. \tag{3}
$$
Indeed take the convex hull of the unit ground vectors' moment arrays minus $e_0$, one array per occupied sector. They belong to $Y$. In any direction in $Y$, the right derivative of the ground energy is the minimum pairing with this hull, since the perturbation preserves sectors. If the hull misses the ball's normal cone at $b$, strict separation gives a direction with positive minimum pairing and nonpositive pairing with the normal cone. At the boundary perturb it slightly toward $-b$ to make it inward. This contradicts maximality. Taking square roots of the convex weights gives (3).
