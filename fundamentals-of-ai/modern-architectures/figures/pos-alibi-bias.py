"""ALiBi bias matrices -lambda_a (t - s) for s <= t, for heads a = 1, 2, 4, 8 of h = 8 heads (slopes 2^(-8a/h)) and
n = 8 positions; the masked entries s > t are left blank, and all heads share one colour scale."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

import numpy as np  # noqa: E402

h, n = 8, 8
t = np.arange(1, n + 1)[:, None]
s = np.arange(1, n + 1)[None, :]
fig, axes = plt.subplots(1, 4, figsize=(11.0, 3.3))
for ax, a in zip(axes, (1, 2, 4, 8)):
    lam = 2.0 ** (-8 * a / h)
    B = np.where(s <= t, -lam * (t - s), np.nan)
    im = ax.imshow(B, cmap="Blues_r", vmin=-(n - 1) / 2, vmax=0)
    ax.set_title(rf"head $a={a}$, $\lambda_a = 2^{{-{a}}}$", fontsize=10)
    ax.set_xticks(range(n), [str(k) for k in range(1, n + 1)], fontsize=7)
    ax.set_yticks(range(n), [str(k) for k in range(1, n + 1)], fontsize=7)
    ax.set_xlabel(r"key position $s$", fontsize=9)
    if a == 1:
        ax.set_ylabel(r"query position $t$", fontsize=9)
fig.colorbar(im, ax=axes, shrink=0.8, label=r"bias $-\lambda_a (t - s)$")
save_figure(fig, "pos-alibi-bias")
