"""Expected fraction of dropped tokens under uniform random top-1 routing, against the capacity factor, with the second-moment bound."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

import numpy as np  # noqa: E402
from math import lgamma  # noqa: E402


def binom_pmf(m, q):
    j = np.arange(m + 1)
    logc = np.array([lgamma(m + 1) - lgamma(i + 1) - lgamma(m - i + 1) for i in j])
    return j, np.exp(logc + j * np.log(q) + (m - j) * np.log1p(-q))


E = 64
gammas = np.linspace(0.5, 2.5, 161)
fig, ax = plt.subplots(figsize=(6.2, 3.8))
for colour, mu in zip([STATEMENT, ACCENT, EXAMPLE], [8, 64, 512]):
    m = mu * E
    j, p = binom_pmf(m, 1 / E)
    drop = []
    for g in gammas:
        kap = np.floor(g * m / E)
        drop.append(E * float((np.clip(j - kap, 0, None) * p).sum()) / m)
    ax.plot(gammas, drop, color=colour, lw=1.6, label=rf"$m/E = {mu}$")
    if mu == 64:
        s2 = mu * (1 - 1 / E)
        kap = np.floor(gammas * mu)
        bound = 0.5 * (np.sqrt(s2 + (kap - mu) ** 2) - (kap - mu)) / mu
        ax.plot(gammas, bound, color=colour, lw=1.0, ls="--", label=r"bound, $m/E = 64$")
ax.set_yscale("log")
ax.set_ylim(1e-6, 1)
ax.set_xlabel(r"capacity factor $\gamma$")
ax.set_ylabel("expected fraction dropped")
ax.legend(frameon=False)
fig.tight_layout()
save_figure(fig, "moe-overflow")
