"""Capítulo 29. Figuras conceptuales 29.1 y 29.2: las dos mitades de un
2^3 (I = +ABC e I = -ABC) y lo que detectan los puntos centrales."""
import itertools
import numpy as np
import matplotlib.pyplot as plt

# Figura 29.1. Fracciones complementarias del 2^3
pts = list(itertools.product([-1, 1], repeat=3))
fig = plt.figure(figsize=(7, 3.0))
for k, (signo, tit) in enumerate([(1, "(a) Fracción I = +ABC"),
                                   (-1, "(b) Fracción I = −ABC")]):
    ax = fig.add_subplot(1, 2, k + 1, projection="3d")
    for p in pts:
        for q in pts:
            if sum(abs(np.subtract(p, q))) == 2:
                ax.plot(*zip(p, q), color="0.7", lw=0.6)
    for a, b, c in pts:
        dentro = a * b * c == signo
        ax.scatter(a, b, c, s=40 if dentro else 14,
                   color="black" if dentro else "white",
                   edgecolor="black")
    ax.set_xticks([-1, 1], ["−", "+"])
    ax.set_yticks([-1, 1], ["−", "+"])
    ax.set_zticks([-1, 1], ["−", "+"])
    ax.set_xlabel("A", fontsize=7)
    ax.set_ylabel("B", fontsize=7)
    ax.set_zlabel("C", fontsize=7)
    ax.tick_params(labelsize=6)
    for eje in (ax.xaxis, ax.yaxis, ax.zaxis):
        eje.set_pane_color((1, 1, 1, 0))
    ax.set_title(tit, fontsize=7.5)
fig.tight_layout()
fig.savefig("fig29_01_fracciones.png", dpi=300)

# Figura 29.2. Puntos centrales: sin curvatura y con curvatura
x = np.linspace(-1.2, 1.2, 100)
fig, ax = plt.subplots(1, 2, figsize=(7, 2.6), sharey=True)
for a, (y, tit) in zip(ax, [(12 + 1.0 * x, "(a) Sin curvatura: el centro "
                             "cae en la recta"),
                            (12.9 + 1.0 * x - 0.8 * x ** 2,
                             "(b) Con curvatura: el centro se aleja")]):
    a.plot(x, y, color="0.5", lw=1)
    ye = np.interp([-1, 1], x, y)
    a.plot([-1, 1], ye, "o--", color="black", ms=5, lw=0.8,
           label="esquinas del factorial")
    yc = np.interp(0, x, y)
    a.plot(0, yc, "*", color="black", ms=11, label="punto central")
    a.plot(0, ye.mean(), "o", mfc="white", color="black", ms=5,
           label="media de las esquinas")
    a.set_title(tit, fontsize=7.5)
    a.set_xticks([-1, 0, 1], ["bajo", "centro", "alto"])
    a.tick_params(labelsize=6.5)
    a.spines[["top", "right"]].set_visible(False)
ax[0].set_ylabel("respuesta", fontsize=7)
ax[1].legend(fontsize=6, frameon=False, loc="lower right")
fig.tight_layout()
fig.savefig("fig29_02_curvatura.png", dpi=300)
