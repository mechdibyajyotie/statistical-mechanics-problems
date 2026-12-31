# Statistical Mechanics: Questions and Solutions

Twenty-five worked statistical mechanics problems with detailed solutions and notes on the transfer matrix method for one-dimensional lattice and spin models. The material covers equilibrium statistical physics, partition functions, the thermodynamic limit, spin correlations, canonical and grand canonical ensembles, and phase transitions in the Ising, Blume–Capel and classical XY models.

Prepared by Dibyajyoti Mech for the Statistical Mechanics course at IISER Kolkata, taught by Prof. Pradeep Kumar Mohanty.

[Read the complete notes (PDF)](main.pdf) · [LaTeX source](main.tex) · [Individual solutions](Solutions/)

## Motivation

The transfer-matrix formalism replaces the sum over exponentially many configurations of a one-dimensional system by a finite matrix product. Its spectrum connects microscopic interactions to the free energy, fluctuations and correlation lengths.

## Transfer-matrix formalism

For a homogeneous nearest-neighbour chain, the local Boltzmann weights are

$$M_{ab}=\exp[-\beta E_{\mathrm{bond}}(a,b)], \qquad \beta=(k_BT)^{-1}.$$

![Transfer-matrix multiplication and periodic closure](assets/scienceplots-transfer-matrix.svg)

| Quantity | Transfer-matrix expression |
| --- | --- |
| Partition function (periodic chain) | $Z=\operatorname{Tr}(M^L)$ |
| Free energy per site | $f_\infty=-\beta^{-1}\ln\lambda_0$ |
| Connected correlation decay | $G_c(r)\propto(\lambda_*/\lambda_0)^r$ |
| Correlation length | $\xi^{-1}=\ln(\lambda_0/\lvert\lambda_*\rvert)$ |

Here $\lambda_0$ is the dominant eigenvalue and $\lambda_*$ is the subleading eigenvalue of largest magnitude that couples to the observable, assuming a single dominant contribution.

For the zero-field ferromagnetic Ising chain, $G(r)=(\tanh K)^r$ with $K=\beta J$. Correlations persist over longer distances at lower temperatures, without a finite-temperature phase transition.

![Ising spin correlations as a function of separation for three temperatures](assets/scienceplots-ising-correlations.svg)

The [transfer-matrix notes](transfer-matrix.tex) develop these results for open and periodic boundaries, pinned spins, nonuniform and longer-range interactions, and continuous states. The problem sheets also cover canonical and grand canonical ensembles, the Blume–Capel and XY models, phase transitions, and critical scaling.

The figures can be regenerated using [the Python script](scripts/make_readme_figures.py) (SciencePlots and LaTeX MathPazo). Compile the complete notes with `latexmk -pdf main.tex`.

## Citation

Mech, D. (2026). *Statistical Mechanics: Questions and Solutions*. [GitHub repository](https://github.com/mechdibyajyotie/statistical-mechanics-problems).

```bibtex
@misc{mech2026statmech,
  author = {Mech, Dibyajyoti},
  title  = {Statistical Mechanics: Questions and Solutions},
  year   = {2026},
  url    = {https://github.com/mechdibyajyotie/statistical-mechanics-problems}
}
```
