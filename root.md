# Exact feasibility and the full lower bound

Seek $w=u+\xi,\ c=c^0+b$. Apply the block inverse to the negative of the initial residual
$(Su,(\Gamma(u,u)-e_0)/2)$ plus the negative of
$$
 (V(b)\xi,\ \Gamma(\xi,\xi)/2).
$$
Use the maximum of $\|\xi\|_2,|b|$ as the unknown norm. The real symmetric bilinear map polarizing the quadratic part has norm at most $4+80+400<500$ into the data norm by page 4 (the last term bounds $100|\Gamma|/2$ by $400$ on the unit ball).

At $\delta=1$ take $R=10^{-7}$. We have
$$
 80(10^{-9}+500 R^2)<R,\qquad 80\cdot1000R<.009.
$$
For $1<\delta\le1.000000001$ take $R=10^{-5}$ instead. Using page 8, $80(6\cdot10^{-8}+500R^2)<R$ and $80\cdot1000R=.8$. Thus contraction gives an exact solution in this ball. Each column remains nonzero.

## Positivity outside the two ground directions

Use the whole complex oscillator form domain. The form of $A=S+V(b)$ is Hermitian by symmetry and differs from that of $S$ by at most $8R$ times the form of $H$. On $P_{\rm osc}^\perp$ we have $S\ge.10H$:

* The six rotation sectors decouple. In sectors 0 and 1 use page 9 on the orthogonal complements, also valid for complex coefficients. In sectors 3 through 5 use $.9H\ge.9\cdot7>5.62$.
* In sector 2 split off level two. For $S-.1H$ the diagonal bounds are $3.76-.5$ and $.9\cdot17-5.62$. The cross block has norm below $4.16$ by the sum of nonconstant coefficients. The product of the diagonal bounds exceeds $4.16^2$.

Consequently $A$ is strictly positive on this complement. It kills both independent columns of $w$ in the form sense. Their span projects injectively, hence bijectively, onto the two-plane $P_{\rm osc}$. Subtracting a combination of the columns reduces any vector to the complement without changing the form value. This proves nonnegativity and identifies the entire kernel.
