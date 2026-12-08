"""Capítulo 36. Función de pérdida de Taguchi del caudal y tarjeta de
puntuación (scorecard) del diseño del gotero antes de liberarlo."""
import numpy as np
from scipy.stats import norm
import matplotlib.pyplot as plt

# 1. Pérdida: meta 2.00 L/h; a ±0.20 L/h el agricultor pierde 0.60 USD
m, d0, a0 = 2.00, 0.20, 0.60
k = a0 / d0**2
volumen = 8_000_000                       # goteros por año
disenos = {"Gotero de referencia": (2.06, 0.09),
           "Gotero nuevo": (2.00, 0.035)}
print(f"k = {a0} / {d0}^2 = {k:.1f} USD por (L/h)^2")
for nom, (mu, s) in disenos.items():
    perd = k * (s**2 + (mu - m)**2)
    tot = f"{perd * volumen:,.0f}".replace(",", " ")
    print(f"{nom:<21} pérdida {perd:.4f} USD/gotero  "
          f"{tot} USD/año")
a_planta = 0.04                           # costo de rechazo en planta
tol_planta = d0 * np.sqrt(a_planta / a0)
print(f"Tolerancia de fabricación: ±{tol_planta:.3f} L/h\n")

# 2. Tarjeta de puntuación: CTQ, límites, media y sigma previstas
ctq = [("Caudal en campo (L/h)", 1.80, 2.20, 2.00, 0.035),
       ("Juego de la membrana (mm)", 0.20, 0.40, 0.30, 0.02134),
       ("Fuerza de retención (N)", 40, None, 58.0, 4.2)]
filas = []
for nom, lie, lse, mu, s in ctq:
    p = norm.cdf((lie - mu) / s)
    if lse is not None:
        p += norm.sf((lse - mu) / s)
    filas.append((nom, p))
filas.append(("Obstrucción a 1 000 h", 2 / 5000))   # prueba: 2 de 5 000
print(f"{'CTQ':<27}{'DPMO':>10}{'nivel sigma':>13}")
rty = 1.0
for nom, p in filas:
    rty *= 1 - p
    print(f"{nom:<27}{p * 1e6:>10.1f}{norm.isf(p) + 1.5:>13.2f}")
dpmo = (1 - rty) / len(filas) * 1e6
print(f"RTY previsto {rty:.5f}; DPMO global {dpmo:.1f}; "
      f"nivel sigma {norm.isf(dpmo / 1e6) + 1.5:.2f}")

fig, (a1, a2) = plt.subplots(1, 2, figsize=(7, 2.8),
                             gridspec_kw={"width_ratios": [1.2, 1]})
y = np.linspace(1.75, 2.30, 400)
for (nom, (mu, s)), c in zip(disenos.items(), ("0.85", "0.55")):
    a1.fill_between(y, norm.pdf(y, mu, s), color=c, label=nom)
a1.set_yticks([])
a1.set_ylabel("densidad", fontsize=7)
a1.legend(fontsize=6, frameon=False, loc="upper left")
b = a1.twinx()
b.plot(y, k * (y - m)**2, color="black", lw=1.1)
b.set_ylabel("pérdida (USD por gotero)", fontsize=7)
a1.axvline(m, color="0.4", lw=0.6, ls=":")
a1.set_xlabel("caudal (L/h)", fontsize=7)
a1.set_title("(a) pérdida cuadrática y distribuciones", fontsize=7.5)
nombres = [f[0].split(" (")[0] for f in filas]
sig = [norm.isf(p) + 1.5 for _, p in filas]
a2.barh(range(4), sig, color=["0.75", "0.75", "0.75", "0.35"],
        edgecolor="black", lw=0.5)
a2.axvline(4.5, color="black", ls="--", lw=0.8)
a2.text(4.55, -0.55, "meta 4.5", fontsize=6)
a2.set_yticks(range(4))
a2.set_yticklabels(nombres, fontsize=6.3)
a2.invert_yaxis()
a2.set_xlabel("nivel sigma previsto", fontsize=7)
a2.set_title("(b) tarjeta de puntuación", fontsize=7.5)
for a in (a1, b, a2):
    a.tick_params(labelsize=6.5)
    a.spines["top"].set_visible(False)
for a in (a1, a2):
    a.spines["right"].set_visible(False)
fig.tight_layout()
fig.savefig("cap36_perdida_scorecard.png", dpi=300)
