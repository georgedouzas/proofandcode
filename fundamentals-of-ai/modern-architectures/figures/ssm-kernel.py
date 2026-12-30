"""Convolution kernel kappa_k = C Abar^k Bbar / Delta of a damped oscillator SSM, A = [[-alpha, -omega], [omega, -alpha]]
with alpha = 0.5, omega = 2 pi, B = (1, 0), C = (1, 0), Delta = 0.1, under zero-order hold and the bilinear rule, against
the continuous impulse response C exp(tA) B."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

import numpy as np  # noqa: E402

alpha, omega, delta, n = 0.5, 2 * np.pi, 0.1, 40
A = np.array([[-alpha, -omega], [omega, -alpha]])
B = np.array([1.0, 0.0])
C = np.array([1.0, 0.0])
I = np.eye(2)


def expm(M):
    w, V = np.linalg.eig(M)
    return (V @ np.diag(np.exp(w)) @ np.linalg.inv(V)).real


A_zoh = expm(delta * A)
B_zoh = np.linalg.solve(delta * A, (A_zoh - I) @ (delta * B))
A_bil = np.linalg.solve(I - delta / 2 * A, I + delta / 2 * A)
B_bil = np.linalg.solve(I - delta / 2 * A, delta * B)


def kernel(Ab, Bb):
    out, v = [], Bb.copy()
    for _ in range(n):
        out.append(C @ v)
        v = Ab @ v
    return np.array(out) / delta


t = np.linspace(0, (n - 1) * delta, 400)
cont = [C @ expm(s * A) @ B for s in t]
k = np.arange(n)
fig, ax = plt.subplots(figsize=(6.2, 3.4))
ax.plot(t, cont, color=MUTED, lw=1.0, label=r"$\mathbf{C}e^{t\mathbf{A}}\mathbf{B}$")
ax.plot(k * delta, kernel(A_zoh, B_zoh), "o", ms=3.5, color=ACCENT, label="zero-order hold")
ax.plot(k * delta, kernel(A_bil, B_bil), "s", ms=3.0, mfc="none", color=STATEMENT, label="bilinear")
ax.axhline(0, color=GRID, lw=0.8)
ax.set_xlabel(r"$t = k\Delta$")
ax.set_ylabel(r"$\kappa_k / \Delta$")
ax.legend(frameon=False, fontsize=FONT_SIZE - 1)
fig.tight_layout()
save_figure(fig, "ssm-kernel")
