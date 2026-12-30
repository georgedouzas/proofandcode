"""Squared norm of the residual stream at initialisation, per layer, in the simplified pre-norm and post-norm models, against the bounds of the growth theorem."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

import numpy as np  # noqa: E402

d, n, D, trials = 64, 16, 24, 400
rng = np.random.default_rng(11)


def rms0(v):
    return v * np.sqrt(d) / np.linalg.norm(v, axis=-1, keepdims=True)


causal = np.tril(np.ones((n, n))) / np.arange(1, n + 1)[:, None]
pre = np.zeros((D + 1, n))
post = np.zeros((D + 1, n))
for _ in range(trials):
    h = rng.normal(0, 1, size=(n, d))
    g = h.copy()
    pre[0] += (h ** 2).sum(axis=1)
    for l in range(1, D + 1):
        WV, W1, W2 = (rng.normal(0, 1 / np.sqrt(d), size=(d, d)) for _ in range(3))
        h = h + (causal @ rms0(h)) @ WV.T
        h = h + np.maximum(rms0(h) @ W1.T, 0) @ W2.T
        pre[l] += (h ** 2).sum(axis=1)
        u = rms0(g + (causal @ g) @ WV.T)
        v = u + np.maximum(u @ W1.T, 0) @ W2.T
        post[l] += (v ** 2).sum(axis=1)
        g = rms0(v)
pre /= trials * d
post /= trials * d
ls = np.arange(D + 1)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
ax.fill_between(ls, 1 + ls / 2, 1 + 1.5 * ls, color=GRID, alpha=0.5, lw=0, label="bounds of the theorem")
ax.plot(ls, pre[:, 0], "o-", color=ACCENT, ms=3, lw=1.2, label=r"pre-norm, position $t = 1$")
ax.plot(ls, pre[:, -1], "s-", color=EXAMPLE, ms=3, lw=1.2, label=rf"pre-norm, position $t = {n}$")
ax.plot(ls[1:], post[1:, -1], "^-", color=STATEMENT, ms=3, lw=1.2, label=rf"post-norm, input of the last norm, $t = {n}$")
ax.set_xlabel(r"layer $l$")
ax.set_ylabel(r"mean of $\|\mathbf{h}_t^{(l)}\|_2^2 / d$")
ax.legend(frameon=False, fontsize=9, loc="upper left")
fig.tight_layout()
save_figure(fig, "res-stream-growth")
print("pre t=1 at D:", round(pre[-1, 0], 3), "exact", 1 + 1.5 * D, "| pre t=n:", round(pre[-1, -1], 3), "| post:", round(post[1:, -1].mean(), 3))
