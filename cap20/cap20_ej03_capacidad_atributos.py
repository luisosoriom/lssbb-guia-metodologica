"""Capítulo 20. Capacidad por atributos: frascos con la etiqueta mal
colocada en 25 lotes de 400 frascos. Verifica control con una carta p y
expresa la capacidad como ppm, Z de referencia y nivel sigma.
Caso: fabricante de cosméticos."""
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

rng = np.random.default_rng(400)
n, lotes = 400, 25
defect = rng.binomial(n, 0.012, lotes)
p = defect / n
p_bar = defect.sum() / (n * lotes)
lcs = p_bar + 3 * np.sqrt(p_bar * (1 - p_bar) / n)
fuera = np.sum(p > lcs)
z = stats.norm.isf(p_bar)                   # Z de referencia (largo plazo)
ic = stats.beta.ppf([0.025, 0.975], defect.sum() + [0, 1],
                    n * lotes - defect.sum() + [1, 0])
print(f"Defectuosos: {defect.sum()} de {n * lotes}  p = {p_bar:.4f}  "
      f"lotes fuera de control: {fuera}")
print(f"ppm = {1e6 * p_bar:.0f}  (IC 95 %: {1e6 * ic[0]:.0f} a "
      f"{1e6 * ic[1]:.0f})")
print(f"Z de referencia = {z:.2f}  Ppk equivalente = Z / 3 = {z / 3:.2f}")
print(f"Nivel sigma (corto plazo, con desplazamiento de 1.5) = "
      f"{z + 1.5:.2f}")

# Gráfico: carta p y estabilización del % defectuoso acumulado
fig, ax = plt.subplots(1, 2, figsize=(7, 2.6))
a = ax[0]
a.plot(range(1, lotes + 1), 100 * p, color="black", marker="o", ms=3,
       lw=0.8)
a.axhline(100 * p_bar, color="black", lw=0.7)
a.axhline(100 * lcs, color="black", ls="--", lw=0.7)
a.text(lotes + 0.6, 100 * lcs, "LSC", fontsize=6.5, va="center")
a.set_xlim(0, lotes + 3)
a.set_title("(a) Carta p: % defectuoso por lote", fontsize=8)
a.set_xlabel("lote", fontsize=7)
a = ax[1]
acum = 100 * np.cumsum(defect) / (n * np.arange(1, lotes + 1))
a.plot(range(1, lotes + 1), acum, color="black", marker="s", ms=3, lw=0.8)
a.axhline(100 * p_bar, color="black", ls=":", lw=0.7)
a.set_title("(b) % defectuoso acumulado: se estabiliza", fontsize=8)
a.set_xlabel("lotes acumulados", fontsize=7)
for a in ax:
    a.tick_params(labelsize=7)
    a.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap20_capacidad_atributos.png", dpi=300)
