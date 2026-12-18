# Six lower bounds for entire intervals

Use this table of exact decimals. $H=2N+1$ and $P_1=|1\rangle\langle1|$.

| $A$ | $B$ | $U$ | $T$ | $\gamma$ |
|---:|---:|---:|---:|---:|
| 1 | 1.1 | .229669 | 1.501262 | 1.48365334 |
| 1.1 | 1.15 | .187380 | 1.385196 | .94423698 |
| 1.15 | 1.175 | .165381 | 1.337709 | .68304528 |
| 1.175 | 1.19 | .153888 | 1.312345 | .52392051 |
| 1.19 | 1.1975 | .146785 | 1.300656 | .45525671 |
| 1.1975 | 1.2 | .143167 | 1.296943 | .43840291 |

For each row we certify at $B$ the operator inequality
$$
 H+V+\gamma P_1\ge T I, \tag{1}
$$
where $V$ is a real symmetric sum of finitely many nonzero alphabet displacements. It vanishes in expectation on feasible states there. This is not a lower bound of $T$ on the mean of $H$ alone.

**Application.** Let $C=U+.0003$ and $t=A/B$. Suppose a pure state at some $\delta\in[A,B]$ has cost at most $AC/\delta$. After centering and loss, its new cost is at most $tC$, while its new one-photon probability obeys
$$
 q_1\le (tC)^2/(2-C)+tC(1-t).
$$
Indeed $\eta x\le tC$, $x\le C$, and $\eta\ge t$. For all six rows, rational arithmetic in [lower.py](lower.py) gives
$$
 T-1-2t C-\gamma\left[(tC)^2/(2-C)+tC(1-t)\right]>.00025 .
$$
This contradicts (1). Thus $m_1(\delta)>AC/\delta$ by attainment or infeasibility. The minimum displayed slack is between $.0002716$ and $.0002717$.

The $U$ values are convenient comparison points, not claimed optimal costs. Later we show $m_2(\delta)<A(U-.00004)/\delta+.00012$. The difference exceeds $.00034(10/11)-.00012>1/6000$ since $A/B\ge10/11$.
