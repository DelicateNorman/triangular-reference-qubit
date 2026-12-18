# Certified finite matrices

For $p=(i,j)$ write $z_p=i+\omega j$, $d_p=|z_p|^2=i^2+ij+j^2$. The orbit of $p$ under rotations through multiples of $\pi/3$ and reflection has size $M_p=6$ on the two walls $j=0$ or $i=j$ of the nonzero chamber $i\ge j\ge0$, and size 12 otherwise. Use the following seven representatives in order:
$$
 (1,0),(1,1),(2,0),(2,1),(3,0),(2,2),(3,1).
$$
In [trial.json](trial.json) each row contains $10^4 A,10^4 B,10^6 U$, a vector for separate upper checks, $10^6 T$ and eight integers. Divide the last eight by $10^8$: the first seven give $c_p$ **per point** on the respective orbits and the last gives $\gamma$. Define
$$
 V=\sum_{p} c_p \sum_{q\in{\rm orbit}(p)}W_{\sqrt{hB}z_q}.
$$
It is Hermitian and $\|V\|\le\sum M_p|c_p|<14$.

## Compression to levels 0 through 299

Only entries $m,n$ with $m-n$ divisible by six survive the rotational sum. The factor on the radial displacement at $r=\sqrt{hB d_p}$ is $M_p\cos((m-n)\arg z_p)$ by number rotation. Compute the cosine using powers of $\omega$ with $\omega^2=\omega-1$: divide the real part by $d_p^{|m-n|/2}$. Real symmetric blocks suffice to test positivity on complex vectors.

The radial matrix $D_{mn}=\langle m|W_r|n\rangle$ starts with $D_{m0}=e^{-r^2/2}r^m/\sqrt{m!}$. From $W_ra^\dagger=(a^\dagger-r)W_r$,
$$
 D_{m,n+1}=(\sqrt m D_{m-1,n}-r D_{mn})/\sqrt{n+1}.
$$
No entries above level 299 are needed for this recursion.

For the compression of $H+V+\gamma P_1-TI$, subtract $10^{-7}$ on levels below 48 and one on levels 48 through 299. In each of the six blocks eliminate from highest to lowest by scalar Schur complements. All pivots are strictly positive using 768-bit ball arithmetic. This proves (1) on the compression with the indicated margins. The next page justifies their sufficiency.
