# One reference qubit suffices at every triangular area

[15-page proof](proof.pdf) · [Exact inputs](data.json) · [Node output](scan_output.txt) · [Other results](results.txt) · [Scope and controls](checks.md) · [Development log](log.md) · [Timed excerpts](trace.jsonl)

**Proposed full answer for review** to [#2690](https://github.com/OpenRSI-Foundation/physics-commons/issues/2690), developed after the proposal. For every real $\delta\ge1$, we obtain $m_2(\delta)=m_\infty(\delta)$ and a unique optimal signal density operator. Its rank is two through $\delta=1.2535$ and one from $\delta=1.27$ on. Both endpoints are inclusive. The theorem includes the intermediate interval without locating the exact change of rank.

This concerns one use, the infinite triangular alphabet of area $\pi\delta$, zero error, a retained noiseless reference and photon cost charged only to the signal. The proof compares against all finite-energy densities. It does not impose a symmetry or a number cutoff on competitors.

1. [Result](result.md), [notation](notation.md), [operator bounds](estimates.md), [trial requirements](hypotheses.md).
2. [Dual maximization](optimum.md), [projection](project.md), [small remainder](control.md), [boundary exclusion](boundary.md), [uniqueness](unique.md).
3. [Data convention](data.md), [nodes](finite.md), [infinite tails](extension.md), [continuum](errors.md), [sector tests](sectors.md), [rank ranges and prior large-area results](ranges.md).

## Reproduce the computations

Use Python 3.12.3 with python-flint 0.9.0 and assertions enabled in this folder. The scan is the slow step. Without arguments it runs all 25 strips; optional integer strip indices select a subset for inspection, which does not verify the whole range.

~~~sh
python3 -B scan.py
python3 -B cover.py
python3 -B sectors.py
python3 -B budgets.py
python3 -B independent.py
python3 -B translations.py
~~~

[scan.py](scan.py) uses [nodes.py](nodes.py) to evaluate the full residual before taking any oscillator compression. The [last two checks](checks.md) are independent diagnostics. No trial generation is required. The exploratory [search](search.py) and [fit](build.py) use NumPy 2.5.5 and SciPy 1.18.1; the latter writes generated.json and may give different integers. To regenerate the print version use **python3 -B render.py** with Pandoc, pdfLaTeX, newtx, sourcesanspro, titlesec and fancyhdr.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) for research, derivations, code, verification and writing. Original text and data CC BY 4.0, original code Apache-2.0.
