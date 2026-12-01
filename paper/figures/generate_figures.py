"""Generate model and exact-formula figures for the pure SSH paper.

The quantitative curves use only the constants and limits stated in Theorem 1
and Proposition 1 of paper/main.tex; they are not simulation data.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle


OUT = Path(__file__).resolve().parent
BLUE = "#2463A6"
ORANGE = "#D55E00"
DARK = "#273746"
LIGHT = "#E8EEF3"


def draw_model() -> None:
    fig, ax = plt.subplots(figsize=(7.2, 3.8))
    ax.set_aspect("equal")
    ax.set_xlim(-0.35, 4.05)
    ax.set_ylim(-0.25, 2.90)
    ax.axis("off")

    sites = [(x, y) for x in range(3) for y in range(3)]
    for x in range(3):
        for y in range(3):
            if x < 2:
                ax.plot([x, x + 1], [y, y], color="#7F8C8D", lw=1.8, zorder=1)
            if y < 2:
                ax.plot([x, x], [y, y + 1], color="#7F8C8D", lw=1.8, zorder=1)

    # Each edge has one oscillator icon; the offset keeps its spring visible
    # without obscuring the lattice bond.
    for x in range(2):
        for y in range(3):
            cx, cy = x + 0.5, y + 0.11
            ax.plot([cx - 0.19, cx - 0.09, cx - 0.03, cx + 0.03, cx + 0.09, cx + 0.19],
                    [cy, cy + 0.10, cy - 0.10, cy + 0.10, cy - 0.10, cy],
                    color=ORANGE, lw=1.45, zorder=3)
    for x in range(3):
        for y in range(2):
            cx, cy = x + 0.12, y + 0.5
            ax.plot([cx, cx + 0.10, cx - 0.10, cx + 0.10, cx - 0.10, cx],
                    [cy - 0.19, cy - 0.09, cy - 0.03, cy + 0.03, cy + 0.09, cy + 0.19],
                    color=ORANGE, lw=1.45, zorder=3)

    for x, y in sites:
        ax.add_patch(Circle((x, y), 0.105, facecolor=BLUE, edgecolor="white", lw=1.0, zorder=4))
        ax.text(x, y, "e", ha="center", va="center", color="white", fontsize=8, weight="bold", zorder=5)

    ax.text(2.45, 1.88, "electron sites", color=BLUE, fontsize=10, va="center")
    ax.text(2.45, 1.53, "bond oscillators", color=ORANGE, fontsize=10, va="center")
    ax.annotate("hopping changes\nwith bond displacement", xy=(2.22, 0.53), xytext=(2.45, 0.48),
                arrowprops={"arrowstyle": "->", "color": DARK, "lw": 1.0},
                color=DARK, fontsize=9, ha="left", va="center")
    ax.text(0.0, 2.62, "Local view of the periodic square lattice",
            color=DARK, fontsize=11, weight="bold", va="center")
    ax.text(0.0, 2.35, "One quantum oscillator on each nearest-neighbor bond",
            color=DARK, fontsize=10, va="center")
    fig.tight_layout(pad=0.35)
    fig.savefig(OUT / "model_schematic.pdf", bbox_inches="tight")
    fig.savefig(OUT / "model_schematic.png", dpi=160, bbox_inches="tight")
    plt.close(fig)


def draw_pair_bound() -> None:
    distances = list(range(1, 21))
    amplitude = 341 / 103
    ratio = 32 / 341
    envelope = [amplitude * ratio**distance for distance in distances]

    staircase = list(range(1, 20, 2))
    endpoint = [4 / (3.141592653589793**4 * distance**2) for distance in staircase]

    fig, ax = plt.subplots(figsize=(7.2, 4.2))
    ax.plot(distances, envelope, color=BLUE, lw=2.0,
            label=r"Theorem envelope $Aq^d$")
    ax.scatter(staircase, endpoint, color=ORANGE, edgecolor="white", linewidth=0.7,
               s=48, zorder=3, label=r"Free endpoint $4/(\pi^4d_m^2)$, odd $d_m$")
    ax.set_yscale("log")
    ax.set_xlabel("Graph distance")
    ax.set_ylabel("Correlation bound / limiting magnitude")
    ax.set_xlim(0.5, 20.5)
    ax.set_xticks(range(1, 21, 2))
    ax.grid(True, which="both", color=LIGHT, linewidth=0.8)
    ax.legend(frameon=False, loc="lower left", fontsize=9)
    ax.set_title("Exact formulas in distinct parameter regimes", color=DARK, fontsize=11)
    fig.tight_layout(pad=0.5)
    fig.savefig(OUT / "pair_bound.pdf", bbox_inches="tight")
    fig.savefig(OUT / "pair_bound.png", dpi=160, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    draw_model()
    draw_pair_bound()
