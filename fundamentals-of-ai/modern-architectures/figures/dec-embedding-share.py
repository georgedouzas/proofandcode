"""Share of the parameters of a decoder-only model held by the token embedding, against the width d, with D = d/64."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

import numpy as np  # noqa: E402


def count(V, nctx, d, D):
    """Tied embeddings, learned positions, d_ff = 4d, every bias, LayerNorm: the exact count of the section."""
    return V * d + nctx * d + D * (12 * d * d + 13 * d) + 2 * d


d = np.arange(256, 12288 + 1, 64, dtype=float)
D = d / 64
fig, ax = plt.subplots(figsize=(6.2, 3.6))
for V, c in [(32000, EXAMPLE), (50257, ACCENT), (128000, EXERCISE)]:
    ax.plot(d, V * d / count(V, 2048, d, D), color=c, lw=1.6, label=rf"$V = {V:,}$".replace(",", r"\,"))
points = [("GPT-2 small", 768, 12, 1024), ("GPT-2 XL", 1600, 48, 1024), ("GPT-3", 12288, 96, 2048)]
for name, dd, DD, nn in points:
    share = 50257 * dd / count(50257, nn, dd, DD)
    ax.plot([dd], [share], "o", color=STATEMENT, ms=5)
    ax.annotate(name, (dd, share), textcoords="offset points", xytext=(6, 6), fontsize=9, color=INK)
ax.set_xscale("log")
ax.set_xlabel(r"width $d$")
ax.set_ylabel(r"share of $N$ in $\mathbf{W}_E$")
ax.set_ylim(0, 0.8)
ax.legend(frameon=False)
fig.tight_layout()
save_figure(fig, "dec-embedding-share")
