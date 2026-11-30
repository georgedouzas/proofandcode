"""Rotary position embedding of one 2-D pair: the same query pair rotated by t*theta_c at positions t = 0, ..., 7, for a
fast pair (theta_0 = 1) and a slower pair (theta_1 = 0.1) of a head with d_k = 8 and base 10 000."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

import numpy as np  # noqa: E402

q = np.array([1.0, 0.35])
fig, axes = plt.subplots(1, 2, figsize=(8.4, 4.2))
for ax, theta, title in ((axes[0], 1.0, r"fast pair, $\theta_0 = 1$"), (axes[1], 0.1, r"slow pair, $\theta_1 = 0.1$")):
    circle = np.linspace(0, 2 * np.pi, 300)
    r = np.linalg.norm(q)
    ax.plot(r * np.cos(circle), r * np.sin(circle), color=GRID, lw=0.8)
    for t in range(8):
        a = t * theta
        v = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]]) @ q
        colour = ACCENT if t else STATEMENT
        ax.annotate("", xy=v, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=colour, lw=1.4))
        if theta == 1.0 or t in (0, 7):
            ax.text(1.13 * v[0], 1.13 * v[1], rf"$t={t}$", ha="center", va="center", fontsize=9, color=INK)
    ax.set_aspect("equal")
    ax.set_xlim(-1.4, 1.4)
    ax.set_ylim(-1.4, 1.4)
    ax.axhline(0, color=GRID, lw=0.6)
    ax.axvline(0, color=GRID, lw=0.6)
    ax.set_title(title)
    ax.set_xticks([])
    ax.set_yticks([])
save_figure(fig, "pos-rope-rotation")
