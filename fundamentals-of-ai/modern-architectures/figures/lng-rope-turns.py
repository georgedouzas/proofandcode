"""Number of full turns (L - 1) theta_c / (2 pi) that the relative angle of each RoPE pair c makes over the trained
distances, for d_k = 128 and base b = 10^4, at L = 2048 and L = 8192."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

import numpy as np  # noqa: E402

d_k, c = 128, 1e4
j = np.arange(d_k // 2)
theta = c ** (-2 * j / d_k)
fig, ax = plt.subplots(figsize=(6.2, 3.6))
for L, col in [(2048, ACCENT), (8192, EXAMPLE)]:
    turns = (L - 1) * theta / (2 * np.pi)
    ax.semilogy(j, turns, "o", ms=3, color=col, label=rf"$L = {L}$: {int(np.sum(turns < 1))} pairs below one turn")
ax.axhline(1.0, color=STATEMENT, lw=1.0, ls="--")
ax.set_xlabel(r"pair index $c$")
ax.set_ylabel(r"turns $(L-1)\theta_c / 2\pi$")
ax.legend(frameon=False, fontsize=FONT_SIZE - 1)
fig.tight_layout()
save_figure(fig, "lng-rope-turns")
