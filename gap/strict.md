# Neither channel can stay optimal

Let $\mu$ be a nonzero input adjoint-lattice point and $y=e^{i\theta}\mu$. In (3) the rotated **output** point $z$ is $\sqrt q\,y$ under loss and $y/\sqrt q$ under amplification. After removing $e^{-|z|^2/2}$, independent of $\theta$, the matrix element is
$$
 \sum_{n=0}^\infty\frac{q^n}{n!}
 \overline{\phi^{(n)}(\sqrt q\,\bar z)}\,
 \psi^{(n)}(-\sqrt q\,\bar z).
 \tag{4}
$$
Indeed normal ordering gives the inner product of the two scaled Bargmann functions translated by $+\bar z$ and $-\bar z$. Equivalently verify first on polynomials by expanding $W_z$.

For clarity, the series and its angular derivative are real analytic in $q$ through zero and up to any $q<1$. The arguments are $q\bar y$ or $\bar y$, with the indicated signs. On bounded sets $|\phi^{(n)}(v)|/\sqrt{n!}\le \exp(O(\sqrt n+\log(n+2)))$ for fixed $\phi$ and similarly for $\psi$: use $|f(u)|\le\|f\|e^{|u|^2/2}$ and the Cauchy estimate on circles of radius $\sqrt n$ for $n\ge1$, allowing fixed derivatives and polynomial factors. The same estimates hold uniformly for truncated inputs. This justifies passage from polynomials and normal convergence for complex $|q|<1$ locally, conjugating coefficients before complexifying the real parameter. Hence vanishing of the derivative on the open interval forces all Taylor coefficients to vanish at zero.

**Loss.** The coefficient of $q$ in the angular derivative is
$$
 i\mu\,\overline{\phi'(0)}\psi(0)
 +i\bar\mu\,\overline{\phi(0)}\psi'(0).
$$
The $n=1$ constant evaluation contributes no angular dependence at this order. Taking two nonparallel $\mu$ forces both products to vanish. For any $j\ge1$ with $f^{(j)}(0)\ne0$, take $\phi=f^{(j-1)}$, $\psi=f^{(j)}$ to contradict this.

**Amplification.** Each $n$th coefficient is a separate product in (4). Choose $n$ at least the two zero orders of $f$ at $\pm\bar\mu$ (order zero at a nonzero value). Multiply $f$ by a power of $u-\bar\mu$ to make $\phi$ vanish to exact order $n+1$ at $\bar\mu$ and by a power of $u+\bar\mu$ to make $\psi$ vanish to exact order $n$ at $-\bar\mu$. The angular derivative of that product is nonzero. This rules out the other equality.

The weak inequalities bound the decrease of $m$ from $d$ to $D$ by $(D-d)(1+m(D))/d$, proving local Lipschitz continuity. Page 2's compactness argument then gives closedness of each equality set, including at 1.
