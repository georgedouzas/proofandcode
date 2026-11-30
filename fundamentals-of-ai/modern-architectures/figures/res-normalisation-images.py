"""Images of RMS normalisation and layer normalisation in two dimensions: the circle of radius sqrt(2) and the two points +-(1, -1)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

import numpy as np  # noqa: E402

rng = np.random.default_rng(7)
x = rng.normal(0.6, 1.0, size=(40, 2))
rms = x / np.sqrt((x ** 2).mean(axis=1, keepdims=True))
c = x - x.mean(axis=1, keepdims=True)
ln = c / np.sqrt((c ** 2).mean(axis=1, keepdims=True))
theta = np.linspace(0, 2 * np.pi, 400)
r = np.sqrt(2)
fig, axes = plt.subplots(1, 2, figsize=(8.4, 4.0))
for ax, y, title in ((axes[0], rms, r"RMS normalisation $\mathrm{RMS}_0$"), (axes[1], ln, r"layer normalisation $\mathrm{LN}_0$")):
    ax.plot(r * np.cos(theta), r * np.sin(theta), color=GRID, lw=1.0)
    ax.plot([-3, 3], [3, -3], color=GRID, lw=1.0, ls="--")
    for p, q in zip(x, y):
        ax.plot([p[0], q[0]], [p[1], q[1]], color=GRID, lw=0.6)
    ax.plot(x[:, 0], x[:, 1], "o", color=MUTED, ms=3.5, label=r"inputs $\mathbf{x}$")
    ax.plot(y[:, 0], y[:, 1], "o", color=ACCENT if ax is axes[0] else STATEMENT, ms=5, label="outputs")
    ax.set_xlim(-3, 3)
    ax.set_ylim(-3, 3)
    ax.set_aspect("equal")
    ax.axhline(0, color=GRID, lw=0.6)
    ax.axvline(0, color=GRID, lw=0.6)
    ax.set_xlabel(r"$x_1$")
    ax.set_ylabel(r"$x_2$")
    ax.set_title(title, fontsize=FONT_SIZE)
    ax.legend(frameon=False, loc="lower left", fontsize=9)
fig.tight_layout()
save_figure(fig, "res-normalisation-images")
