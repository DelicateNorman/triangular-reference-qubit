# One qubit saves photons for triangular displacements

[12-page proof](proof.pdf) · [Check details](tests.md) · [Outputs](check_output.txt) · [Log](log.md) · [Timed tool excerpts](trace.jsonl)

Follow-up to [proposal #2690](https://github.com/OpenRSI-Foundation/physics-commons/issues/2690). For every real $1\le\delta\le6/5$, the one-qubit photon cost is lower than the unassisted cost by more than $1/6000$. The proof covers the infinite alphabet, arbitrary complex scalar probes and two-component witnesses. We also prove strict scaling inequalities for the unrestricted cost and closedness of the set on which a fixed reference dimension attains it. These results do not decide whether a qubit is always sufficient.

1. [Results](result.md) · [Centering and loss](center.md) · [Comparison](compare.md) · [Matrix certificate](finite.md) · [Tail](leak.md).
2. [Two-component Gram correction](gram.md) · [Trials](trials.md) · [Uniform interpolation](interpolate.md).
3. [Gaussian channels](channels.md) · [Stationarity](stationary.md) · [Strictness](strict.md) · [Consequences](where.md).

Run from this folder with Python 3.12.3, python-flint 0.9.0, assertions enabled:

~~~sh
python3 -B lower.py
python3 -B second.py
python3 -B strips.py
python3 -B contrast.py
python3 -B upper.py
~~~

[trial.json](trial.json) and [columns.json](columns.json) are the fixed integer inputs. No numerical search is needed. For exploration only, [draft.py](draft.py) and [build.py](build.py) generate trial files with NumPy 2.5.5, SciPy 1.18.1 and [search.py](search.py) from our [initial work](https://github.com/DelicateNorman/triangular-reference-qubit/tree/7a67488c547d3aec354c8eab9fac8effa4eb0336); use a scratch directory as they write the input names and may give different numbers. To typeset run **python3 -B render.py** with Pandoc, pdfLaTeX, newtx, sourcesanspro, titlesec and fancyhdr.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) for research, derivations, testing, software and writing. Original text and data CC BY 4.0; original code Apache-2.0.
