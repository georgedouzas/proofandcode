"""Hand-made routing of 64 tokens to 8 experts with top-1 routing: loads, and the capacities for capacity factors 1 and 1.25."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

import numpy as np  # noqa: E402

loads = np.array([13, 11, 9, 8, 7, 6, 5, 5])
E, m = len(loads), int(loads.sum())
experts = np.arange(1, E + 1)
fig, ax = plt.subplots(figsize=(6.2, 3.4))
kept = np.minimum(loads, 8)
ax.bar(experts, kept, color=ACCENT, width=0.7, label="processed at $\\kappa = 8$")
ax.bar(experts, loads - kept, bottom=kept, color=STATEMENT, width=0.7, label="dropped at $\\kappa = 8$")
ax.axhline(8, color=INK, lw=1.0, ls="--")
ax.axhline(10, color=MUTED, lw=1.0, ls=":")
ax.text(E + 0.45, 8.2, r"$\gamma = 1$", va="bottom", ha="left", color=INK)
ax.text(E + 0.45, 10.2, r"$\gamma = 1.25$", va="bottom", ha="left", color=MUTED)
ax.set_xticks(experts)
ax.set_xlim(0.4, E + 2.1)
ax.set_ylim(0, 16)
ax.set_xlabel(r"expert $i$")
ax.set_ylabel(r"tokens routed $X_i$")
ax.legend(frameon=False, loc="upper right", ncol=2)
fig.tight_layout()
save_figure(fig, "moe-routing-histogram")
