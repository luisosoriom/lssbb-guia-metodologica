"""Capítulo 24. Figuras conceptuales 24.1 a 24.3: regiones de rechazo de
una y dos colas, variación entre y dentro de grupos en el ANOVA, y
patrones de interacción."""
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats


def limpio(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(labelsize=6.5)


# Figura 24.1. Una cola y dos colas con α = 0.05
fig, ax = plt.subplots(1, 2, figsize=(7, 2.4), sharey=True)
g = np.linspace(-4, 4, 400)
for a, (tit, cortes) in zip(ax, [(r"(a) Dos colas: $H_1$: μ ≠ μ$_0$",
                                  [-1.96, 1.96]),
                                 (r"(b) Una cola: $H_1$: μ > μ$_0$",
                                  [1.645])]):
    a.plot(g, stats.norm.pdf(g), color="black", lw=1)
    if len(cortes) == 2:
        for c, lado in ((cortes[0], g <= cortes[0]),
                        (cortes[1], g >= cortes[1])):
            a.fill_between(g[lado], stats.norm.pdf(g[lado]), color="0.35")
            a.text(c, -0.045, f"{c:+.2f}", ha="center", fontsize=6.5)
        a.text(2.9, 0.12, "α/2 = 0.025", ha="center", fontsize=6.5)
        a.text(-2.9, 0.12, "α/2 = 0.025", ha="center", fontsize=6.5)
    else:
        lado = g >= cortes[0]
        a.fill_between(g[lado], stats.norm.pdf(g[lado]), color="0.35")
        a.text(cortes[0], -0.045, f"+{cortes[0]:.3f}", ha="center",
               fontsize=6.5)
        a.text(2.9, 0.12, "α = 0.05", ha="center", fontsize=6.5)
    a.text(0, 0.18, r"no se rechaza $H_0$", ha="center", fontsize=6.5)
    a.set_title(tit, fontsize=7.5)
    a.set_yticks([])
    a.set_ylim(-0.06, 0.42)
    a.set_xlabel("estadístico z", fontsize=7)
    limpio(a)
    a.spines["left"].set_visible(False)
fig.tight_layout()
fig.savefig("fig24_01_colas.png", dpi=300)

# Figura 24.2. Mismas medias, distinta variación dentro de los grupos
rng = np.random.default_rng(3)
medias = [84.5, 86.0, 85.0]
fig, ax = plt.subplots(1, 2, figsize=(7, 2.5), sharey=True)
for a, s, tit in zip(ax, (0.4, 1.6),
                     ("(a) Poca variación dentro: F grande",
                      "(b) Mucha variación dentro: F chica")):
    for i, m in enumerate(medias):
        y = m + rng.normal(0, s, 8)
        a.plot(np.full(8, i) + rng.uniform(-0.12, 0.12, 8), y, "o",
               ms=3, mfc="0.75", mec="black", mew=0.4)
        a.plot([i - 0.25, i + 0.25], [m, m], color="black", lw=1.5)
    a.axhline(np.mean(medias), color="black", ls="--", lw=0.7)
    a.set_xticks([0, 1, 2], ["grupo 1", "grupo 2", "grupo 3"])
    a.set_title(tit, fontsize=7.5)
    limpio(a)
ax[0].set_ylabel("respuesta", fontsize=7)
fig.tight_layout()
fig.savefig("fig24_02_entre_dentro.png", dpi=300)

# Figura 24.3. Patrones de interacción
fig, ax = plt.subplots(1, 3, figsize=(7, 2.3), sharey=True)
x = ["bajo", "alto"]
casos = [("(a) Sin interacción", [10, 14], [12, 16]),
         ("(b) Interacción sin cruce", [10, 12], [11, 17]),
         ("(c) Interacción con cruce", [10, 16], [15, 11])]
for a, (tit, b1, b2) in zip(ax, casos):
    a.plot(x, b1, "o-", color="black", ms=3.5, lw=1, label="B1")
    a.plot(x, b2, "s--", color="black", ms=3.5, lw=1, label="B2")
    a.set_title(tit, fontsize=7.5)
    a.set_xlabel("nivel del factor A", fontsize=7)
    a.set_xlim(-0.3, 1.3)
    limpio(a)
ax[0].set_ylabel("media de la respuesta", fontsize=7)
ax[0].legend(fontsize=6.5, frameon=False, loc="upper left")
fig.tight_layout()
fig.savefig("fig24_03_interaccion.png", dpi=300)
