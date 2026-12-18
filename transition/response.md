# Testing a difference quotient by transposition

Write $\sigma=w-u$ and $b=d-c$. At two parameters $t$ and $s$ let $\nabla$ be the divided difference (second value minus first over $s-t$), and use bars for arithmetic means. Denote the nonlinear map by
$$
 \mathcal F_t(a,p)=(A_t(p)a,(f_t(a)-e_0)/2),\qquad
 \partial_{s,t}\mathcal F=(\mathcal F_s-\mathcal F_t)/(s-t)
$$
with the latter acting on **fixed** inputs. From the exact and trial equations, and exact midpoint linearization of the quadratic terms,
$$
 \begin{aligned}
 L_s(\bar w,\bar d)(\nabla\sigma,\nabla b)
  ={}&-(\nabla R_0,\nabla B)\\
 &-\partial_{s,t}\mathcal F(w_t,d_t)+\partial_{s,t}\mathcal F(u_t,c_t)\\
 &-\big[L_s(\bar w,\bar d)-L_s(\bar u,\bar c)\big]\,(\nabla u,\nabla c).
 \end{aligned} \tag{3}
$$
This chooses the parameter $s$ for the input differences. For $s$ sufficiently near $t$, continuity puts $(\bar w,\bar d)$ inside the radius for (2).

Let $e$ be a sector-one moment array in $Y_2$. Solve the **strong** problem
$$
 L_s(\bar w,\bar d)(h,p)=(0,e).
$$
The operator is symmetric under the Hilbert and unweighted sequence pairings, even though its strong domain and target norms differ. Testing (3) against $(h,p)$ gives precisely $\langle e,\nabla b\rangle$. For $e\to f_t(y_t)$ in $Y_2$, the test vectors converge to the corresponding inverse at $t$ by continuity on fixed inputs and (2). This includes $e=f_s(y_s)$ and $e=f_t(y_t)$ by (1).

The right side after testing converges, continuously in the base parameter. Indeed $\partial_{s,t}\mathcal F$ only needs convergence after pairing the first component against $h$ and the second against $p$. For the first this uses the radial derivative of a correlation against $h$; for the second it uses that of an autocorrelation. Both hold with uniform bounds by (1). All other terms use only the polynomial derivatives and strong continuity. Thus the two choices of $e$ give a common limit. This avoids applying a strong implicit derivative theorem to the moving Weyl operators.
