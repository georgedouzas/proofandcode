"""The prefix scan of eight elements in three rounds: in round r, position t combines the value held at t - 2^(r-1)
with its own (an arrow), so after round r it holds the product of the last 2^r elements up to t."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

n, rounds = 8, 3
fig, ax = plt.subplots(figsize=(6.4, 3.6))


def label(r, t):
    lo = max(1, t - 2 ** r + 1)
    return f"{t}" if lo == t else f"{lo}:{t}"


for r in range(rounds + 1):
    y = rounds - r
    for t in range(1, n + 1):
        full = max(1, t - 2 ** r + 1) == 1
        ax.add_patch(plt.Rectangle((t - 0.42, y - 0.22), 0.84, 0.44, fc="white",
                                   ec=EXAMPLE if full else ACCENT, lw=1.6 if full else 1.0))
        ax.text(t, y, label(r, t), ha="center", va="center", fontsize=FONT_SIZE - 2, color=INK)
    if r < rounds:
        step = 2 ** r
        for t in range(1, n + 1):
            ax.annotate("", xy=(t, y - 0.75), xytext=(t, y - 0.24),
                        arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=0.8))
            if t > step:
                ax.annotate("", xy=(t - 0.1, y - 0.75), xytext=(t - step + 0.1, y - 0.24),
                            arrowprops=dict(arrowstyle="-|>", color=STATEMENT, lw=0.9))
    ax.text(0.2, y, f"round {r}" if r else "input", ha="right", va="center", fontsize=FONT_SIZE - 2, color=MUTED)
ax.set_xlim(-0.9, n + 0.6)
ax.set_ylim(-0.5, rounds + 0.5)
ax.axis("off")
fig.tight_layout()
save_figure(fig, "ssm-scan")
