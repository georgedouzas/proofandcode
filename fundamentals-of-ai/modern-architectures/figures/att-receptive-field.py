"""Positions that reach position t = 12 through D = 3 sliding-window layers with w = 4: at depth l the reachable
positions are those from 12 - l(w - 1) to 12."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

n, w, D, t = 12, 4, 3, 12
fig, ax = plt.subplots(figsize=(6.4, 2.9))
for l in range(D + 1):
    lo = max(1, t - (D - l) * (w - 1))        # positions of layer l that lie on a path to (D, t)
    for s in range(1, n + 1):
        on = lo <= s <= t if l < D else s == t
        if l < D and on:
            for r in range(s, min(s + w - 1, t) + 1):
                if max(1, t - (D - l - 1) * (w - 1)) <= r <= t:
                    ax.plot([s, r], [l, l + 1], color=GRID, lw=0.8, zorder=1)
        ax.scatter(s, l, s=70, color=STATEMENT if on else "white", edgecolor=INK if on else MUTED, lw=0.9, zorder=2)
ax.set_xticks(range(1, n + 1))
ax.set_yticks(range(D + 1), ["input", "layer 1", "layer 2", "layer 3"])
ax.set_xlabel("position")
ax.set_xlim(0.4, n + 0.6)
ax.set_ylim(-0.5, D + 0.5)
for side in ["top", "right", "left"]:
    ax.spines[side].set_visible(False)
fig.tight_layout()
save_figure(fig, "att-receptive-field")
