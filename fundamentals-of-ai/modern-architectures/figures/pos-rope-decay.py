"""Su et al.'s relative upper bound of RoPE, A(Delta) = (2/d_k) sum_{c=1}^{d_k/2} |S_c(Delta)| with
S_c(Delta) = sum_{c'<c} exp(i Delta theta_c'), for d_k = 128 and base 10 000, against the long-run average bound."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

import numpy as np  # noqa: E402

dk, base = 128, 1e4
theta = base ** (-2 * np.arange(dk // 2) / dk)
delta = np.arange(0, 1001)
A = np.abs(np.cumsum(np.exp(1j * np.outer(delta, theta)), axis=1)).mean(axis=1)
bound = np.sqrt(np.arange(1, dk // 2 + 1)).mean()
fig, ax = plt.subplots(figsize=(6.0, 3.8))
ax.plot(delta, A, color=ACCENT, lw=1.2, label=r"$A(\Delta)$")
ax.axhline(bound, color=STATEMENT, lw=1.2, ls="--", label=r"$\frac{2}{d_k}\sum_c \sqrt{c}$ (long-run average bound)")
ax.set_xlabel(r"relative distance $\Delta = t - s$")
ax.set_ylabel(r"relative upper bound $A(\Delta)$")
ax.set_ylim(0, 34)
ax.grid(True, color=GRID, lw=0.6)
ax.legend(frameon=False, loc="upper right")
save_figure(fig, "pos-rope-decay")
