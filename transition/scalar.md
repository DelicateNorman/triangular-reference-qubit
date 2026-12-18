# The unassisted optimum near the transition

Here and on the next two pages all assertions are local about $t_c$. We prove that the pure optimum is the state on $w_t$ **even among nonsymmetric inputs** near $t_c$. On the right this is already known. For the other side one cannot just restrict the scalar optimization to sector zero.

At $t_c$, $A_t(d)$ is the full supporting operator by page 6. Its kernel is exactly the span of $w_t,y_t$ since $g(t_c)=0$. The remaining spectrum is separated by a positive gap. Thus for some fixed $\kappa>0$ near this point,
$$
 A_t(d)\ge\kappa I\quad\text{on }\{w_t,y_t\}^{\perp}.
$$
Indeed we have norm resolvent continuity as on page 6, uniform lower boundedness by the form estimates and a continuous two-line spectral projection. By continuity the two diagonal nearest moments remain distinct, and the cross entry stays nonzero.

Suppose there is a sequence $t\uparrow t_c$ with a feasible scalar unit vector $\psi$ not proportional to $w_t$ at cost no higher than that of $w_t$. Write
$$
 \psi=a w_t+b y_t+z,\qquad z\perp w_t,y_t.
$$
By the feasibility comparison,
$$
 0\ge\langle\psi,A_t(d)\psi\rangle\ge g(t)|b|^2+\kappa\|z\|^2.
$$
Hence $b\ne0$ and $\|z\|=o(|b|)$. In each of the six nearest expectation tests, dropping $z$ costs at most $2\|z\|+\|z\|^2$.

Average those equations over the six rotations. The sector cross terms disappear, the $w_t$ moment vanishes by itself, and the $y_t$ diagonal moment stays away from zero. Thus $b\to0$, and $|a|\to1$. Now take the first harmonic selecting $\bar a b\langle w_t,W_t y_t\rangle$. Its modulus is bounded below by a positive constant times $|b|$, but the discarded terms are $o(|b|)$. This contradiction proves the claim.

In particular $1+2m_1=-d(0)$ locally, with $d(0)$ denoting the origin coefficient, not a parameter value. The argument uses expansions of actual feasible vectors, without a compactness assumption on near optimizers beyond the spectral gap.
