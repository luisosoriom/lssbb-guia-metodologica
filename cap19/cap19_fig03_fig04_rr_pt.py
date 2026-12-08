"""Capítulo 19. Figura 19.3: repetibilidad, reproducibilidad, Gage R&R y
el modelo proceso + medición = variación total. Figura 19.4: razón
precisión/tolerancia (P/T) para 10 %, 100 % y 200 %."""
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

x = np.linspace(-6, 6, 600)
fig, ax = plt.subplots(1, 4, figsize=(7, 2.1))
a = ax[0]
a.plot(x, stats.norm.pdf(x, 0, 0.8), color="black", lw=1)
a.annotate("", (-2.4, 0.03), (2.4, 0.03),
           arrowprops=dict(arrowstyle="<->", lw=0.7))
a.set_title("(a) Repetibilidad:\nun operador, una pieza", fontsize=7)
a = ax[1]
for m, ls in [(-2.5, "-"), (0, "--"), (2.5, ":")]:
    a.plot(x, stats.norm.pdf(x, m, 0.6), color="black", ls=ls, lw=1)
a.annotate("", (-2.5, 0.72), (2.5, 0.72),
           arrowprops=dict(arrowstyle="<->", lw=0.7))
a.text(0, 0.76, "diferencia entre\npromedios", fontsize=6, ha="center")
a.set_ylim(0, 0.95)
a.set_title("(b) Reproducibilidad:\noperadores A, B y C", fontsize=7)
a = ax[2]
for m in (-1.2, 0, 1.2):
    a.plot(x, stats.norm.pdf(x, m, 0.8), color="0.6", lw=0.8)
a.plot(x, stats.norm.pdf(x, 0, np.sqrt(0.8 ** 2 + 0.96)), color="black",
       lw=1.4)
a.set_title("(c) Gage R&R: las dos\nfuentes combinadas", fontsize=7)
a = ax[3]
for m, s, ls, t in [(-3.2, 0.7, "-", "proceso"), (0, 0.45, "--",
                    "medición"), (3.0, 0.84, ":", "total")]:
    a.plot(x, stats.norm.pdf(x, m, s), color="black", ls=ls, lw=1)
    a.text(m, stats.norm.pdf(m, m, s) + 0.04, t, fontsize=6, ha="center")
a.text(-1.6, 0.35, "+", fontsize=10, ha="center")
a.text(1.5, 0.35, "=", fontsize=10, ha="center")
a.set_ylim(0, 1.05)
a.set_title("(d) σ²total = σ²proceso\n+ σ²medición", fontsize=7)
for a in ax:
    a.set_yticks([])
    a.set_xticks([])
    a.spines[["top", "right", "left"]].set_visible(False)
fig.tight_layout()
fig.savefig("fig19_03_repetibilidad_reproducibilidad.png", dpi=300)
plt.close(fig)

fig, ax = plt.subplots(3, 1, figsize=(7, 3.0), sharex=True)
lie, lse = -3, 3
for a, pt in zip(ax, [0.10, 1.00, 2.00]):
    s = pt * (lse - lie) / 6                       # P/T = 6σ / tolerancia
    xx = np.linspace(-7, 7, 800)
    a.plot(xx, stats.norm.pdf(xx, 0, s), color="black", lw=1)
    a.fill_between(xx, stats.norm.pdf(xx, 0, s), color="0.8")
    for v, t in [(lie, "LIE"), (lse, "LSE")]:
        a.axvline(v, color="black", ls="--", lw=0.8)
    a.text(-6.9, 0.5, f"P/T = {pt:.0%}", fontsize=7.5,
           transform=a.get_xaxis_transform())
    a.set_yticks([])
    a.spines[["top", "right", "left"]].set_visible(False)
ax[0].text(lie, 1.02, "LIE", fontsize=6.5, ha="center",
           transform=ax[0].get_xaxis_transform())
ax[0].text(lse, 1.02, "LSE", fontsize=6.5, ha="center",
           transform=ax[0].get_xaxis_transform())
ax[2].set_xticks([])
ax[2].set_xlabel("Ancho de la variación de la medición (6σ medición) "
                 "frente a la tolerancia", fontsize=7)
fig.tight_layout()
fig.savefig("fig19_04_precision_tolerancia.png", dpi=300)
