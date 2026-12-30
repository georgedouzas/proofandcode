"""Entries (t, s) of the score matrix that causal attention and sliding-window attention with w = 3 keep, for n = 8."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403
from matplotlib.colors import ListedColormap  # noqa: E402

n, w = 8, 3
t = np.arange(1, n + 1)[:, None]
s = np.arange(1, n + 1)[None, :]
causal = (s <= t).astype(float)
window = ((s <= t) & (s > t - w)).astype(float)
fig, axes = plt.subplots(1, 2, figsize=(6.4, 3.3))
for ax, m, title in zip(axes, [causal, window], ["causal: 36 entries", "window $w = 3$: 21 entries"]):
    ax.imshow(m, cmap=ListedColormap(["white", ACCENT]), vmin=0, vmax=1)
    ax.set_xticks(range(n), [str(k) for k in range(1, n + 1)])
    ax.set_yticks(range(n), [str(k) for k in range(1, n + 1)])
    ax.set_xticks(np.arange(-0.5, n), minor=True)
    ax.set_yticks(np.arange(-0.5, n), minor=True)
    ax.grid(which="minor", color=GRID, lw=0.8)
    ax.tick_params(which="minor", length=0)
    ax.set_xlabel("key position $s$")
    ax.set_title(title, fontsize=FONT_SIZE)
axes[0].set_ylabel("query position $t$")
fig.tight_layout()
save_figure(fig, "att-window-mask")
