"""Which key-value head each of h = 8 query heads reads, for multi-head attention (h_kv = 8), grouped-query attention
(h_kv = 2) and multi-query attention (h_kv = 1)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403
from matplotlib.colors import ListedColormap  # noqa: E402

h = 8
fig, axes = plt.subplots(1, 3, figsize=(7.4, 3.2), gridspec_kw={"width_ratios": [8, 2, 1], "wspace": 0.6})
for ax, hkv, title in zip(axes, [8, 2, 1], ["MHA", "GQA", "MQA"]):
    m = np.zeros((h, hkv))
    for i in range(1, h + 1):
        m[i - 1, -(-i * hkv // h) - 1] = 1          # kappa(i) = ceil(i h_kv / h)
    ax.imshow(m, cmap=ListedColormap(["white", ACCENT]), vmin=0, vmax=1, aspect="equal")
    ax.set_xticks(range(hkv), [str(j) for j in range(1, hkv + 1)])
    ax.set_yticks(range(h), [str(i) for i in range(1, h + 1)])
    ax.set_xticks(np.arange(-0.5, hkv), minor=True)
    ax.set_yticks(np.arange(-0.5, h), minor=True)
    ax.grid(which="minor", color=GRID, lw=0.8)
    ax.tick_params(which="minor", length=0)
    ax.set_xlabel("$j$" if hkv < h else "key-value head $j$")
    ax.set_title(title, fontsize=FONT_SIZE)
axes[0].set_ylabel("query head $i$")
save_figure(fig, "att-head-groups")
