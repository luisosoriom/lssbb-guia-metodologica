"""Capítulo 20. Figura 20.1: voz del cliente (límites de especificación) y
voz del proceso (límites de control). Figura 20.7: cuatro situaciones de
Cp y Cpk. Figura 20.8: corto plazo frente a largo plazo (desplazamiento)."""
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

x = np.linspace(-6, 6, 800)

# Figura 20.1
fig, ax = plt.subplots(figsize=(7, 2.6))
y = stats.norm.pdf(x)
ax.plot(x, y, color="black", lw=1)
ax.fill_between(x, y, where=abs(x) <= 3, color="0.85")
for v, t, ls in [(-4.5, "LIE", "-"), (4.5, "LSE", "-"),
                 (-3, "LCI", "--"), (3, "LCS", "--")]:
    ax.vlines(v, 0, 0.47, color="black", ls=ls, lw=1 if ls == "-" else 0.8)
    ax.text(v, 0.49, t, ha="center", fontsize=7.5)
ax.annotate("", (-4.5, 0.43), (4.5, 0.43),
            arrowprops=dict(arrowstyle="<->", lw=0.7))
ax.text(0, 0.44, "voz del cliente: tolerancia (LSE − LIE)", ha="center",
        fontsize=7)
ax.annotate("", (-3, 0.2), (3, 0.2),
            arrowprops=dict(arrowstyle="<->", lw=0.7, ls="--"))
ax.text(0, 0.215, "voz del proceso: 6σ", ha="center", fontsize=7,
        bbox=dict(fc="0.85", ec="none", pad=1))
ax.set_ylim(0, 0.53)
ax.set_yticks([])
ax.set_xticks([])
ax.spines[["top", "right", "left"]].set_visible(False)
fig.tight_layout()
fig.savefig("fig20_01_voz_cliente_proceso.png", dpi=300)
plt.close(fig)

# Figura 20.7: Cp y Cpk en cuatro situaciones (LIE = -3, LSE = 3)
casos = [(0, 0.5, "(a) Centrado y capaz"), (1.5, 0.5, "(b) Capaz pero "
         "descentrado"), (0, 1.0, "(c) Centrado, apenas capaz"),
         (0, 1.5, "(d) Centrado e incapaz")]
fig, ax = plt.subplots(1, 4, figsize=(7, 2.2), sharey=True)
for a, (mu, s, t) in zip(ax, casos):
    y = stats.norm.pdf(x, mu, s)
    a.plot(x, y, color="black", lw=1)
    a.fill_between(x, y, where=(x < -3) | (x > 3), color="0.3")
    for v in (-3, 3):
        a.axvline(v, color="black", ls="--", lw=0.7)
    cp = 6 / (6 * s)
    cpk = min(3 - mu, mu + 3) / (3 * s)
    a.set_xlabel(f"Cp = {cp:.2f}   Cpk = {cpk:.2f}", fontsize=7)
    a.set_title(t, fontsize=7)
    a.set_xticks([-3, 3], ["LIE", "LSE"])
    a.set_yticks([])
    a.tick_params(labelsize=6.5)
    a.spines[["top", "right", "left"]].set_visible(False)
fig.tight_layout()
fig.savefig("fig20_07_cp_cpk.png", dpi=300)
plt.close(fig)

# Figura 20.8: subgrupos de corto plazo y distribución de largo plazo
rng = np.random.default_rng(20)
medias = rng.normal(0, 0.8, 6)
fig, ax = plt.subplots(1, 2, figsize=(7, 2.5),
                       gridspec_kw={"width_ratios": [1.4, 1]})
for i, m in enumerate(medias):
    d = rng.normal(m, 0.5, 5)
    ax[0].scatter([i] * 5, d, s=8, color="black")
    ax[0].plot([i - .25, i + .25], [m, m], color="black", lw=0.8)
ax[0].axhline(0, color="black", ls=":", lw=0.7)
ax[0].set_xticks(range(6), [f"t{i + 1}" for i in range(6)])
ax[0].set_title("(a) Subgrupos en el tiempo: dentro de cada uno\n"
                "solo hay variación de corto plazo", fontsize=7.5)
ax[0].set_ylabel("característica", fontsize=7)
xx = np.linspace(-4, 4, 400)
ax[1].plot(xx, stats.norm.pdf(xx, 0, 0.5), color="black", lw=1,
           label="corto plazo (σ dentro)")
ax[1].plot(xx, stats.norm.pdf(xx, 0, np.hypot(0.5, 0.8)), color="black",
           ls="--", lw=1, label="largo plazo (σ total)")
ax[1].legend(fontsize=6.5, frameon=False, loc="upper right")
ax[1].set_yticks([])
ax[1].set_title("(b) Los cambios entre subgrupos\nensanchan el largo plazo",
                fontsize=7.5)
for a in ax:
    a.tick_params(labelsize=6.5)
    a.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("fig20_08_corto_largo_plazo.png", dpi=300)
