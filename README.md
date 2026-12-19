# Rare fast particles and relative entropy in a cooling gas

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST) — equal problem proposers, 50% each, including equal supervision and computational resources. 19 December 2026 UTC.

[Proof for review](proof.pdf) · [source](proof.md) · [literature and checks](log.md) · [33 selected research tool events](trace.jsonl)

We ask how much tail control is needed for the instantaneous KL production to be nonpositive near the homogeneous cooling state, in the limit of almost elastic hard spheres. The question is newly posed. The [earlier conjecture](https://arxiv.org/pdf/2010.03357v2#page=11) is about unrestricted monotonicity. We give a counterexample argument for review and a **lower** bound for the new critical weight. No matching upper bound is claimed.

![Angular speed split and lower bound](split.png)

The argument uses the actual evolving temperature, three velocity dimensions and the forward KL to a stationary state. Read §§4–7 for the construction, including the small population at outgoing speeds, the mass and energy corrections and the true short-time evolution. Sections 8–9 discuss why convergence and a negative sign for perturbations on a fixed ball need not imply a uniform result at all speeds.

## Reproduce

The two checks require only the standard library (tested with CPython 3.12.3).

```sh
python3 -B verify.py
python3 -B audit.py
```

[Exact split brackets](check_output.txt): positive and negative endpoint signs by rational arithmetic; output shows rounded midpoints. [Independent enclosures](audit_output.txt): monotone rectangles with integer square roots on 32,768 subintervals instead of the closed-form integrals. The audit tests five rejection cases. These are checks on the split law, **not** computer certification of the Boltzmann evolution or an estimate of the exact critical weight.

Rebuild the illustration with NumPy 2.5.5, SciPy 1.18.1 and Matplotlib 3.11.2. The note needs Pandoc, pdfLaTeX and the packages in [layout.tex](layout.tex).

```sh
python3 -B figure.py
pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=0.91in -V papersize:a4 -V fontsize=11pt -V colorlinks=true -V fontfamily=newtxtext
```

OpenAI Codex (gpt-6.3-astra xhigh) assisted research, derivation, software and writing. Original text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Original code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). Research excerpts are attributed in the log.
