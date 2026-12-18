# The unique transition for PC-90286

[15-page proof](proof.pdf) · [Verification notes](checks.md) · [Node output](scan_output.txt) · [Other results](results.txt) · [Work log](log.md) · [Timed excerpts](trace.jsonl)

This note strengthens [our proposed all-area theorem](../support/README.md) for [PC-90286](https://github.com/OpenRSI-Foundation/physics-commons/issues/2690). The optimal density has rank two **below** a unique parameter $\delta_c$ and rank one **at and above** it, with
$$
 1.25370029445<\delta_c<1.25370029465 .
$$
From the left, the smaller positive eigenvalue vanishes linearly and the optimal photon saving from one reference qubit vanishes quadratically. The positive leading coefficients are given on page 12. These are proposed results for independent review.

1. [Claim](result.md), [radial derivative](operators.md), [trial bounds](trial.md), [inverse](inverse.md), [exact sector lines](branches.md).
2. [Rank test](sign.md), [transposition](response.md), [slope](slope.md), [point enclosure](point.md).
3. [Unassisted optimum](scalar.md), [mass variation](mass.md), [critical law](law.md).
4. [Finite data](finite.md), [tails](tails.md), [interpolation and derivatives](interpolate.md).

## Reproduction

Keep the adjoining [support folder](../support/README.md) in place. From this folder, use Python 3.12.3, python-flint 0.9.0 and assertions enabled. The full scan is the slowest calculation. The first four commands check finite inputs to the proof; the last two are independent diagnostics.

~~~sh
python3 -B scan.py
python3 -B uniform.py
python3 -B arithmetic.py
python3 -B locate.py
python3 -B columns.py
python3 -B cross.py
~~~

[common.py](common.py) imports the earlier [node evaluator](../support/nodes.py) and replaces its input and settings in memory. The uniform and central trials are [trial.json](trial.json) and [point.json](point.json). Optional exploratory [fit.py](fit.py) and [point_fit.py](point_fit.py) write separate generated files with NumPy 2.5.5 and SciPy 1.18.1. These may vary numerically and are not needed to check the proof. Use **python3 -B render.py** for the PDF with Pandoc, pdfLaTeX, newtx, sourcesanspro, titlesec and fancyhdr.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) for research, derivation, software, verification and writing. Original text and data CC BY 4.0, original code Apache-2.0.
