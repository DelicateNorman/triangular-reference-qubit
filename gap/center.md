# Centering and photon loss

Finite minima are attained: projecting onto the first $K$ levels loses trace at most $B/K$ under a cost cap $B$ and changes the density by at most $2\sqrt{B/K}$ in trace norm, by splitting the difference in two terms and using Hilbert–Schmidt Cauchy–Schwarz through the square root. Thus an energy cap gives trace norm precompactness. The cost is lower semicontinuous by positive finite partial sums, a rank cap is closed by continuity of singular values, and bounded displacement tests pass to the limit. Even for varying areas, displacements converge strongly on each fixed alphabet index, which suffices against a fixed trace class operator.

## A one-photon restriction

Displacing a feasible pure state changes each moment only by a phase. It can be centered so $\langle a\rangle=0$ without increasing its cost, by $W_z^*aW_z=a+z$. For a centered pure probe with number probabilities $p_j$ and cost $x<1$,
$$
 p_0p_1=\left|\sum_{j\ge2}\sqrt j\,\bar f_{j-1} f_j\right|^2
 \le (x-p_1)(1-p_0), \qquad 1-p_0\le(x+p_1)/2 .
$$
Here $f_j$ are the number amplitudes. Hence $p_1\le x^2/(2-x)$ by cancellation. This uses purity. A diagonal mixture on levels zero and one need not obey it.

## Transport to a larger area

For $0<\eta\le1$ the pure loss channel has characteristic function
$$
 \chi_{\rm out}(z)=e^{-(1-\eta)|z|^2/2}\chi_{\rm in}(\sqrt\eta\,z),
 \qquad \chi_\rho(z)=\operatorname{Tr}(\rho W_z).
$$
The photon count conditional on input number $j$ is binomial with parameters $j,\eta$ (see the channel derivation below). For $A\le\delta\le B$ set $\eta=\delta/B$. Loss takes a feasible probe at $\delta$ to a feasible density at $B$, with cost $\eta x$. Its one-photon mass obeys
$$
 q_1=\sum_{j\ge1}j\eta(1-\eta)^{j-1}p_j
 \le \eta^2 p_1+\eta(1-\eta)x.
$$
This last estimate is why the pure-state information is still useful after transport even though the output may be mixed.
