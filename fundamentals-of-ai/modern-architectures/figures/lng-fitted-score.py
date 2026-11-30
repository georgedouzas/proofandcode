"""A RoPE score function a(s) fitted by least squares to random values at the trained distances 0..L-1
(d_k = 128, base b = 10^4, L = 2048): small inside the trained range, huge beyond it, smooth between integers."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

import numpy as np  # noqa: E402

d_k, c, L = 128, 1e4, 2048
theta = c ** (-2 * np.arange(d_k // 2) / d_k)


def basis(s):
    phase = np.outer(s, theta)
    return np.concatenate([np.sin(phase), np.cos(phase)], axis=1)


rng = np.random.default_rng(0)
s_train = np.arange(L)
coef = np.linalg.lstsq(basis(s_train), rng.standard_normal(L), rcond=None)[0]
s_all = np.arange(2 * L)
a_all = basis(s_all) @ coef
s_fine = np.arange(25, 75.001, 0.125)
a_fine = basis(s_fine) @ coef

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.4, 3.4))
ax1.semilogy(s_all, np.abs(a_all) + 1e-12, color=ACCENT, lw=0.8)
ax1.axvline(L, color=STATEMENT, lw=1.0, ls="--")
ax1.set_ylim(1e-4, None)
ax1.set_xlabel(r"relative distance $s$")
ax1.set_ylabel(r"$|a(s)|$")
ax1.set_title(r"extrapolation beyond $L = 2048$", fontsize=FONT_SIZE)
ax2.plot(s_fine, a_fine, color=ACCENT, lw=1.2)
ax2.plot(np.arange(25, 76), basis(np.arange(25, 76)) @ coef, "o", color=STATEMENT, ms=3)
ax2.set_xlabel(r"relative distance $s$")
ax2.set_ylabel(r"$a(s)$")
ax2.set_title("interpolation between integers", fontsize=FONT_SIZE)
fig.tight_layout()
save_figure(fig, "lng-fitted-score")
print(f"max |a| on [0, L): {np.abs(a_all[:L]).max():.3f}; max |a| on [L, 2L): {np.abs(a_all[L:]).max():.3g}")
