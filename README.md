# One reference qubit for a triangular displacement alphabet?

**[PC-90286: one rank transition](transition/README.md).** A [second 15-page proof](transition/proof.pdf) sharpens the rank statement. For a unique $\delta_c$ strictly between 1.25370029445 and 1.25370029465, the rank is two below $\delta_c$ and one at and above it. Approaching from below, the smaller eigenvalue vanishes linearly and the photon saving quadratically. This supplement uses the all-area proof below; the all-area proof is independent of the supplement. Both are for mathematical review.

**[Proposed full answer for independent review](support/README.md).** Our [first 15-page proof](support/proof.pdf) gives $m_2=m_\infty$ and a unique optimal signal density operator for every real $\delta\ge1$. It already proves rank two through $\delta=1.2535$ and rank one from $\delta=1.27$ on. See the [finite checks](support/checks.md), [outputs](support/scan_output.txt) and [proof log](support/log.md).

**[Earlier comparison: a strict advantage from one qubit](gap/README.md).** For all real areas from π through 1.2π, one qubit saves more than 1/6000 mean signal photons compared with any unassisted probe. The [12-page proof](gap/proof.pdf) also gives two strict scaling inequalities for the cost with an unrestricted reference. The original proposal uses [this earlier version](https://github.com/DelicateNorman/triangular-reference-qubit/tree/7a67488c547d3aec354c8eab9fac8effa4eb0336).

## Original proposal and local results

[Question](question.md) · [Thirteen-page proof](proof.pdf) · [Check output](check_output.txt) · [Work log](log.md) · [Timed excerpts](trace.jsonl)

Fix the triangular lattice with cell area $\pi\delta$ in the complex displacement plane, $\delta\ge1$. Does a qubit always suffice to minimize probe photons for perfect discrimination, even compared with an arbitrary retained reference?

A qubit always suffices for **feasibility**. Our proposed local result for **optimality** is that for $1\le\delta\le1.000000001$ the unique optimal reduced state has rank exactly two, with photon cost at $\delta=1$ strictly between .22960871938 and .22960871940. Near $\delta=2$ our earlier supporting operator gives rank one. The global result above was obtained after these local results.

1. [Task](question.md), [construction and compactness](feasible.md), [variables](spaces.md), [uniform estimates](estimates.md).
2. [Trial](inputs.md), [residual](residual.md), [tails and projections](projections.md), [variation in area](motion.md).
3. [Inverse estimate](invert.md), [surjectivity](proof.md), [contraction and positivity](root.md), [global optimality at the certified areas](optimal.md).
4. [Near two, a finite obstruction criterion and references](context.md).

## Reproduction

Run from this directory with assertions on. Tested with Python 3.12.3 and python-flint 0.9.0.

~~~sh
python3 -B ball.py
python3 -B projections.py
python3 -B budgets.py
~~~

* [ball.py](ball.py) uses [integer input](trial.json), signed lattice convolution and 2304-bit ball arithmetic. The residual includes the full number basis. Only the center calculation uses the critical multiplication rule. Two energy perturbations and an incorrect product are negative controls.
* [projections.py](projections.py) uses 1536-bit Bargmann polynomial translations. In addition to the projection and level-two checks, compare the three printed generator entries with the three derivatives from ball.py. This samples the derivative calculation; it does not reproduce the full shell sum.
* [budgets.py](budgets.py) checks rational margins and rejects two unsupported contraction radii. These are checks of fixed author data, not a general proof checker. The analytic steps still need review.

The exploratory [search.py](search.py) uses NumPy 2.5.5 and SciPy 1.18.1. Its function **trial(87, 91)** produced the input before certification. Floating searches can depend on the library and need not be repeated. For the optional PDF use **python3 -B render.py** with Pandoc and pdfLaTeX including newtx, sourcesanspro, titlesec and fancyhdr.

## Provenance

We build on our [no-reference question PC-90240](https://github.com/OpenRSI-Foundation/physics-commons/issues/2450) and [interval calculation for that problem](https://github.com/DelicateNorman/pc-90240-interval/tree/d1b0c0dc33a1328a49a70da840300f088dcde91e). The critical-area calculation here has new data and does not depend on that interval result. See [context](context.md) and [log](log.md) for the distinctions from two-channel discrimination and random-channel learning.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) for research, proof development, coding, checks and writing. Original text and data CC BY 4.0; original code Apache-2.0.
