# One high peak or two?

[21-page note](proof.pdf) · [Text](proof.md) · [Research log](log.md) · [24 technical records](trace.jsonl)

For flat planar heat flow with multiplicative control, two Gaussian observations must simultaneously reach a high threshold. We ask whether the constant-order cost at the separation where a shared peak competes with two independent peaks has a translated kink. See §§1–2 for the model. The conjectured limiting profile remains open to our knowledge. This is a deterministic control question; it assumes no stochastic large-deviation principle.

![Trial and logarithmic crossover](windows.png)

The note gives the logarithmic crossover with a remaining log-log error, and compares one-window and joint growth at fixed separation. Sections 18–21 separately address negative tails for compact final weights and for fixed Gaussian weights, **without** the normalization by the Townes mass used in the upper-tail question.

## Reproduction

With Python 3.12.3, standard library only:

```sh
python trial.py example.json
python controls.py
```

The certificate contains rational coefficients in ascending order for a radial polynomial multiplying a Gaussian, and proposed strict lower and upper bounds for beta, as decimal or rational strings. Use 1–25 coefficients with at least one nonzero. The checker implements §4 using exact arithmetic and the proved inequalities, not a numerical mass estimate. It certifies 0.85355 < beta < 0.87784 for this example. A rejection is inconclusive. It cannot verify a limiting crossover profile.

For independent checks and a figure:

```sh
python -m pip install mpmath==1.3.0 sympy==1.14.0 matplotlib==3.11.2 numpy==2.5.5
python quadrature.py
python identities.py
python tail.py
python plot.py
```

Run without optimization for assertions. Quadrature checks are numerical, the differential identities are symbolic, and the drawing illustrates the scales rather than simulating an optimal control. Rebuild the note with Pandoc and TeX Live:

```sh
pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=0.91in -V papersize:a4 -V fontsize=11pt -V colorlinks=true -V fontfamily=newtxtext
```

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions including supervision and computing resources. Original text and data [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); code [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). Source excerpts belong to the cited authors.
