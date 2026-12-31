"""Regenerate the README figures (SciencePlots and LaTeX MathPazo).

Requires Python packages matplotlib, numpy, SciencePlots, and PyMuPDF, plus
a TeX installation providing pdflatex, PGF, and mathpazo. Run from any directory:
    python scripts/make_readme_figures.py
"""
from pathlib import Path
from tempfile import TemporaryDirectory

import fitz
import matplotlib
matplotlib.use("pgf")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch
import numpy as np
import scienceplots  # registers the scientific style sheets

ASSETS = Path(__file__).resolve().parents[1] / "assets"
ASSETS.mkdir(exist_ok=True)

plt.style.use(["science"])
plt.rcParams.update({
    "text.usetex": True,
    "pgf.texsystem": "pdflatex",
    "pgf.rcfonts": False,
    "pgf.preamble": r"\usepackage{mathpazo}",
    "text.latex.preamble": r"\usepackage{mathpazo}",
    "font.family": "serif",
    "font.serif": ["Palatino"],
    "font.size": 9,
    "axes.labelsize": 9,
    "legend.fontsize": 8,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "xtick.top": False,
    "ytick.right": False,
    "xtick.direction": "in",
    "ytick.direction": "in",
    "legend.frameon": False,
    "axes.linewidth": .65,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "savefig.facecolor": "white",
    "savefig.transparent": False,
})

BLUE = "#376591"
ORANGE = "#C06B31"
GREEN = "#3D8069"

def export_svg(fig, name, display_width):
    # Render with real LaTeX/MathPazo via PGF, then preserve its vector outlines
    # for GitHub's SVG renderer. No browser-specific font installation needed.
    with TemporaryDirectory() as temp:
        pdf = Path(temp) / (name + ".pdf")
        fig.savefig(pdf, backend="pgf", bbox_inches="tight", pad_inches=.07)
        with fitz.open(pdf) as document:
            print(name, sorted({font[3] for font in document[0].get_fonts()}))
            page = document[0]
            svg = page.get_svg_image(text_as_path=True)
            # Scale the intrinsic display size for README readability while
            # keeping the original vector viewBox and aspect ratio.
            import re
            width = display_width
            height = width * page.rect.height / page.rect.width
            svg = re.sub(r'width="[^"]+" height="[^"]+"',
                         f'width="{width}" height="{height:.2f}"', svg, count=1)
            (ASSETS / (name + ".svg")).write_text(svg, encoding="utf-8")
    plt.close(fig)

def dot(ax, xy, label):
    ax.add_patch(Circle(xy, .073, facecolor="white", edgecolor=BLUE,
                        linewidth=.9, zorder=3))
    ax.text(*xy, label, ha="center", va="center", fontsize=11, zorder=4)

def arrow(ax, start, end, label, label_xy):
    ax.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=9,
                                 color=BLUE, linewidth=.9,
                                 shrinkA=13, shrinkB=13, zorder=2))
    ax.text(*label_xy, label, ha="center", va="center", fontsize=9)

# Diagram: an intermediate sum and a trace are two versions of the same
# contraction. No enclosing panel borders or decorative fills.
fig, (left, right) = plt.subplots(1, 2, figsize=(6.1, 2.35))
fig.subplots_adjust(left=.025, right=.975, bottom=.03, top=.96, wspace=.08)
for ax in (left, right):
    ax.set_xlim(-.04, 1.04)
    ax.set_ylim(-.03, .91)
    ax.set_aspect("equal")
    ax.axis("off")

left.text(.5, .87, r"Matrix multiplication", ha="center", va="center")
a, plus, minus, c = (.08, .48), (.5, .67), (.5, .29), (.92, .48)
arrow(left, a, plus, r"$M_{a+}$", (.265, .65))
arrow(left, a, minus, r"$M_{a-}$", (.265, .30))
arrow(left, plus, c, r"$M_{+c}$", (.735, .65))
arrow(left, minus, c, r"$M_{-c}$", (.735, .30))
for xy, lab in ((a, "$a$"), (plus, "$+$"), (minus, "$-$"), (c, "$c$")):
    dot(left, xy, lab)
left.text(.5, .08, r"$(M^2)_{ac}=\sum_b M_{ab}M_{bc}$",
          ha="center", va="center", fontsize=10)

right.text(.5, .87, r"Periodic closure", ha="center", va="center")
points = [(.5, .70), (.82, .45), (.5, .20), (.18, .45)]
labels = [(r"$M_{12}$", (.72, .64)), (r"$M_{23}$", (.72, .26)),
          (r"$M_{34}$", (.28, .26)), (r"$M_{41}$", (.28, .64))]
for i, (label, label_xy) in enumerate(labels):
    arrow(right, points[i], points[(i + 1) % 4], label, label_xy)
for i, xy in enumerate(points, 1):
    dot(right, xy, rf"$s_{i}$")
right.text(.5, .45, r"$Z=\mathrm{Tr}(M^4)$",
           ha="center", va="center", fontsize=10)
export_svg(fig, "scienceplots-transfer-matrix", 860)

# Correlations in the thermodynamic limit of the zero-field, ferromagnetic
# Ising model; r is in integer lattice spacings.
r = np.arange(11)
fig, ax = plt.subplots(figsize=(3.65, 2.45))
for K, color, marker, line in ((.5, ORANGE, "o", "--"),
                               (1., GREEN, "s", "-."),
                               (2., BLUE, "^", "-")):
    ax.plot(r, np.tanh(K)**r, color=color, marker=marker,
            linestyle=line, linewidth=1.1, markersize=2.8,
            label=rf"$K={K:g}$")
ax.set_xlabel(r"Separation, $r$ (lattice spacings)")
ax.set_ylabel(r"$G(r)$")
ax.set_xlim(-.12, 10.2)
ax.set_ylim(-.025, 1.045)
ax.set_xticks(np.arange(0, 11, 2))
ax.set_yticks(np.linspace(0, 1, 6))
ax.legend(loc="center right", bbox_to_anchor=(.99, .53), handlelength=2.3)
export_svg(fig, "scienceplots-ising-correlations", 620)
