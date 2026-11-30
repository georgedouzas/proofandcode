"""Attention masks of the bidirectional (encoder-only), causal (decoder-only) and prefix language models, n = 6, p = 3."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

import numpy as np  # noqa: E402
from matplotlib.colors import ListedColormap  # noqa: E402

n, p = 6, 3
i, j = np.meshgrid(np.arange(1, n + 1), np.arange(1, n + 1), indexing="ij")
masks = [
    ("bidirectional", np.ones((n, n))),
    ("causal", (j <= i).astype(float)),
    (rf"prefix, $p = {p}$", (j <= np.maximum(i, p)).astype(float)),
]
cmap = ListedColormap(["#f3f4f6", ACCENT])
fig, axes = plt.subplots(1, 3, figsize=(8.4, 3.0))
for ax, (title, m) in zip(axes, masks):
    ax.imshow(m, cmap=cmap, vmin=0, vmax=1)
    ax.set_xticks(range(n))
    ax.set_xticklabels(range(1, n + 1))
    ax.set_yticks(range(n))
    ax.set_yticklabels(range(1, n + 1))
    ax.set_xticks(np.arange(-0.5, n), minor=True)
    ax.set_yticks(np.arange(-0.5, n), minor=True)
    ax.grid(which="minor", color="white", lw=1.2)
    ax.tick_params(which="minor", length=0)
    ax.set_xlabel(r"key position $j$")
    ax.set_title(title, fontsize=FONT_SIZE)
    if title.startswith("prefix"):
        ax.axvline(p - 0.5, color=STATEMENT, lw=1.4, ls="--")
        ax.axhline(p - 0.5, color=STATEMENT, lw=1.4, ls="--")
axes[0].set_ylabel(r"query position $i$")
fig.tight_layout()
save_figure(fig, "dec-mask-patterns")
