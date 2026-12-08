"""Capítulo 32. Figuras conceptuales 32.1 a 32.3: proceso estable e
inestable, zonas y patrones de causas especiales, y longitud promedio
de corrida (ARL) de la carta de medias según el tamaño del subgrupo."""
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# Figura 32.1. Estable frente a inestable
fig, ax = plt.subplots(1, 2, figsize=(7, 2.5), sharey=True)
yy = np.linspace(-4, 6, 300)
for a, medias, desv, tit in [
        (ax[0], [0] * 5, [1] * 5, "(a) estable: solo causas comunes"),
        (ax[1], [0, 1.5, -0.5, 2.5, 0.5], [1, 0.6, 1.4, 0.8, 1.1],
         "(b) inestable: hay causas especiales")]:
    for t, (m, s) in enumerate(zip(medias, desv)):
        f = stats.norm.pdf(yy, m, s)
        a.fill_betweenx(yy, t * 2, t * 2 + f * 2.2, color="0.75",
                        ec="black", lw=0.6)
    a.set_title(tit, fontsize=7.5)
    a.set_xticks([1, 3, 5, 7, 9], [f"t{i}" for i in range(1, 6)])
    a.set_xlabel("tiempo", fontsize=7)
    a.tick_params(labelsize=6.5)
    a.spines[["top", "right"]].set_visible(False)
ax[0].set_ylabel("característica medida", fontsize=7)
fig.tight_layout()
fig.savefig("fig32_01_estable.png", dpi=300)

# Figura 32.2. Zonas y cuatro patrones de causas especiales
pat = {"(a) un punto fuera de 3σ (regla 1)":
       [0.3, -0.5, 0.8, -0.2, 0.1, 3.4, 0.2, -0.6, 0.4, -0.1],
       "(b) nueve del mismo lado (regla 2)":
       [-0.4, 0.6, 0.3, 0.9, 0.2, 1.1, 0.5, 0.8, 0.4, 0.7, 1.0, 0.6],
       "(c) seis subiendo (regla 3)":
       [-0.3, 0.4, -0.6, -1.4, -0.9, -0.5, 0.1, 0.8, 1.3, 0.2],
       "(d) dos de tres más allá de 2σ (regla 5)":
       [0.2, -0.4, 0.6, 2.3, 1.2, 2.5, -0.1, 0.3, -0.5, 0.2]}
marcas = [[5], list(range(1, 10)), list(range(3, 9)), [3, 5]]
fig, ax = plt.subplots(2, 2, figsize=(7, 3.8), sharey=True)
for a, (tit, z), mk in zip(ax.flat, pat.items(), marcas):
    for k, c in ((3, "0.88"), (2, "0.93"), (1, "0.97")):
        a.axhspan(-k, k, color=c, lw=0)
    for k in (1, 2):
        for sg in (-1, 1):
            a.axhline(sg * k, color="0.6", ls=":", lw=0.6)
    for sg in (-1, 1):
        a.axhline(sg * 3, color="black", ls="--", lw=0.8)
    a.axhline(0, color="black", lw=0.8)
    x = np.arange(1, len(z) + 1)
    a.plot(x, z, "o-", color="black", ms=3, lw=0.7, mfc="white")
    a.plot(x[mk], np.array(z)[mk], "s", color="black", ms=4.5)
    a.set_title(tit, fontsize=7)
    a.set_ylim(-3.8, 3.8)
    a.set_yticks([-3, -2, -1, 0, 1, 2, 3],
                 ["LIC", "", "", "LC", "", "", "LSC"])
    a.tick_params(labelsize=6.5)
    a.spines[["top", "right"]].set_visible(False)
for a, z in zip(ax.flat, pat.values()):
    a.set_xlim(0.5, len(z) + 1.2)
    for y, t in ((2.5, "A"), (1.5, "B"), (0.5, "C")):
        a.text(len(z) + 0.7, y, t, fontsize=6.5, va="center", color="0.3")
fig.tight_layout()
fig.savefig("fig32_02_patrones.png", dpi=300)

# Figura 32.3. ARL de la carta de medias (solo regla 1)
d = np.linspace(0, 3, 301)
fig, ax = plt.subplots(figsize=(5.5, 2.8))
for n, est in ((1, "-"), (4, "--"), (9, ":")):
    p = stats.norm.cdf(-3 + d * np.sqrt(n)) + stats.norm.cdf(-3 - d *
                                                             np.sqrt(n))
    ax.plot(d, 1 / p, est, color="black", lw=1.1, label=f"n = {n}")
ax.set_yscale("log")
ax.set_xlabel("desplazamiento de la media (en σ del proceso)",
              fontsize=7)
ax.set_ylabel("ARL (subgrupos hasta la señal)", fontsize=7)
ax.axhline(370.4, color="0.6", lw=0.6)
ax.text(2.2, 450, "370: falsa alarma promedio", fontsize=6.5)
ax.legend(fontsize=6.5, frameon=False)
ax.tick_params(labelsize=6.5)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("fig32_03_arl.png", dpi=300)
for n in (1, 4, 9):
    for dd in (1.0, 1.5, 2.0):
        p = stats.norm.cdf(-3 + dd * n ** 0.5) + stats.norm.cdf(-3 - dd *
                                                               n ** 0.5)
        print(n, dd, round(1 / p, 1))
