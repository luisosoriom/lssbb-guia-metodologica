"""Capítulo 25. Figuras conceptuales 25.1 y 25.2: de los datos a los
rangos y la distribución chi-cuadrado con sus valores críticos."""
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# Figura 25.1. Datos y rangos: el atípico pesa en la media, no en el rango
a = np.array([12, 15, 18, 40])
b = np.array([9, 10, 11, 14])
todos = np.concatenate([a, b])
rangos = stats.rankdata(todos)
fig, ax = plt.subplots(1, 2, figsize=(7, 2.3))
for x, y, m in ((a, 1, "o"), (b, 0, "s")):
    ax[0].plot(x, np.full(4, y), m, color="black", mfc="0.7", ms=6)
for i, (v, r, y) in enumerate(zip(todos, rangos, [1] * 4 + [0] * 4)):
    dy = 0.22 if (y == 1 or i % 2 == 0) else -0.34
    ax[0].text(v, y + dy, f"{v}", ha="center", fontsize=6.5)
    ax[1].plot(r, y, "os"[y == 0], color="black", mfc="0.7", ms=6)
    ax[1].text(r, y + 0.22, f"{r:.0f}", ha="center", fontsize=6.5)
ax[0].set_title("(a) Datos: 40 domina la media de A", fontsize=7.5)
ax[1].set_title("(b) Rangos: 40 es solo el rango 8", fontsize=7.5)
for a_ in ax:
    a_.set_yticks([0, 1], ["grupo B", "grupo A"])
    a_.set_ylim(-0.5, 1.6)
    a_.tick_params(labelsize=6.5)
    a_.spines[["top", "right"]].set_visible(False)
ax[0].set_xlabel("valor", fontsize=7)
ax[1].set_xlabel("rango en la muestra combinada", fontsize=7)
fig.tight_layout()
fig.savefig("fig25_01_rangos.png", dpi=300)

# Figura 25.2. Distribución chi-cuadrado con 1, 3 y 6 grados de libertad
fig, ax = plt.subplots(figsize=(7, 2.5))
g = np.linspace(0.05, 20, 500)
for gl, ls in ((1, ":"), (3, "-"), (6, "--")):
    c = stats.chi2.ppf(0.95, gl)
    ax.plot(g, stats.chi2.pdf(g, gl), color="black", ls=ls, lw=1.1,
            label=f"gl = {gl}: valor crítico {c:.2f}")
    ax.plot([c, c], [0, stats.chi2.pdf(c, gl)], color="0.4", lw=0.8)
ax.set_ylim(0, 0.32)
ax.set_xlabel("χ²", fontsize=7)
ax.set_yticks([])
ax.legend(fontsize=6.5, frameon=False)
ax.tick_params(labelsize=6.5)
ax.spines[["top", "right", "left"]].set_visible(False)
fig.tight_layout()
fig.savefig("fig25_02_chi2.png", dpi=300)
