# Statistical Mechanics: Questions and Solutions

**25 worked problems · Transfer-matrix formalism · Illustrated derivations**

A study companion for the Statistical Mechanics course at IISER Kolkata. The solutions are prepared by **Dibyajyoti Mech**, for the course taught by **Prof. Pradeep Kumar Mohanty**.

**[Read the complete problem sheets and solutions (PDF)](main.pdf)** · [Transfer-matrix notes (LaTeX)](transfer-matrix.tex) · [Individual solution files](Solutions/)

## Motivation

How do microscopic interactions determine macroscopic equilibrium? Direct enumeration of a chain with $q$ states per site requires summing $q^L$ configurations. The transfer-matrix formalism reorganizes that exponential sum into products of a $q\times q$ matrix. Its leading eigenvalue determines the thermodynamic free energy, while other eigenmodes describe how correlations propagate and decay.

The notes develop this idea from local Boltzmann weights to exact partition functions and correlations, then apply it alongside ensemble methods and scaling arguments in the worked problems. Each derivation emphasizes the physical interpretation, checks limiting cases and distinguishes exact results from approximations.

## Transfer-matrix formalism

![Two bond weights joined by summing a shared spin, and a periodic chain closed by a trace](assets/transfer-matrix.svg)

Write the energy of one bond as $E_{\mathrm{bond}}(a,b)=\varepsilon(a,b)+[v(a)+v(b)]/2$, so the transfer matrix is

$$M_{ab}=\exp[-\beta E_{\mathrm{bond}}(a,b)],\qquad \beta=(k_BT)^{-1}.$$

| Step | Idea | Result |
| --- | --- | --- |
| Compose | Sum over the states shared by two neighbouring bonds | $(M^2)_{ac}=\sum_b M_{ab}M_{bc}$ |
| Close | Apply the boundary condition to the matrix product | $Z_{\mathrm{ring}}=\operatorname{Tr}(M^L)$ |
| Diagonalize | Identify the dominant eigenmode at fixed positive temperature | $f_\infty=-\beta^{-1}\ln\lambda_0$ |
| Insert | Use a diagonal observable matrix to probe correlations | $\langle A_iB_{i+r}\rangle=\operatorname{Tr}(\widehat A M^r\widehat B M^{L-r})/Z$ |

The introductory chapter also treats open and pinned chains, finite-size corrections, nonuniform bonds, longer-range interactions and continuous-state transfer operators. It explains why the longest observable correlation length is set by the largest subleading eigenmode that actually couples to that observable.

### Example: the zero-field Ising chain

For nearest-neighbour ferromagnetic interactions, $K=\beta J$ and the eigenvalues of the two-state transfer matrix are $\lambda_+=2\cosh K$ and $\lambda_-=2\sinh K$. This gives the finite periodic-chain partition function and the thermodynamic-limit correlation function:

$$Z_L=\lambda_+^L+\lambda_-^L,\qquad G(r)=(\tanh K)^r,\quad \xi=-\frac{1}{\ln(\tanh K)}.$$

![Three Ising correlation curves at beta J equal to 0.5, 1 and 2, illustrating the increase of correlation length at lower temperature](assets/ising-correlations.svg)

The finite-temperature free energy of this one-dimensional, short-range model is analytic, even though its correlation length grows as temperature decreases.

## What the problem sheets cover

| Theme | Selected examples |
| --- | --- |
| Counting and canonical equilibrium | Crystal defects, distinguishability and entropy, gamma variables, molecular zipper, trapping potentials, heat capacity and lattice indexing |
| Grand canonical ensembles | Particle-number statistics of a lattice gas and energy fluctuations across ensembles |
| Transfer matrices and correlations | Binary alloy/Ising chain, alternating bonds, bond occupations, pinned spins, two-species lattice models, Blume–Capel chain, classical XY chain and connected correlation modes |
| Phase transitions and scaling | Spectral crossings, mean-field Blume–Capel phase diagram, susceptibility and two-variable critical scaling |

**Suggested reading order:** the transfer-matrix prerequisite first, followed by the Ising example, pinned-spin problems and connected correlations. The exact Blume–Capel chain and its mean-field counterpart provide a useful comparison between exact one-dimensional equilibrium and an approximate phase diagram.

All 25 problems and solutions are included in [the compiled PDF](main.pdf).

## Repository structure

```text
main.pdf                 Complete compiled notes and worked problems
main.tex                 Master LaTeX document
transfer-matrix.tex      Introductory transfer-matrix notes
solution-style.tex       Shared layout, figures and mathematical macros
Solutions/               Individual LaTeX solutions
assets/                  README illustrations
```

To rebuild the PDF using a LaTeX installation with TikZ/PGFPlots and the packages in `solution-style.tex`:

```sh
latexmk -pdf main.tex
```

## Cite this work

> **Suggested citation**
>
> Mech, D. (2026). *Statistical Mechanics: Questions and Solutions*. Course notes and worked problems, GitHub. https://github.com/mechdibyajyotie/statistical-mechanics-problems

```bibtex
@misc{mech2026statmech,
  author       = {Mech, Dibyajyoti},
  title        = {Statistical Mechanics: Questions and Solutions},
  year         = {2026},
  howpublished = {GitHub repository},
  url          = {https://github.com/mechdibyajyotie/statistical-mechanics-problems}
}
```

The course instructor is credited in the original notes. The PDF includes references used in the derivations.
