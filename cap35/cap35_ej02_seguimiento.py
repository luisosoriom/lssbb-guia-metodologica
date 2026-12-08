"""Capítulo 35. Seguimiento después del cierre: carta P mensual de los
resultados urgentes entregados tarde, con los límites de la fase de
controlar, y activación del plan de reacción. Caso: laboratorio clínico."""
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(357)
meses = 12
n = rng.integers(1400, 1650, meses)               # pruebas urgentes por mes
p_real = np.full(meses, 0.038)
p_real[8] = 0.072                  # mes 9: personal nuevo sin capacitar
p_real[9] = 0.045                  # mes 10: plan de reacción en marcha
tarde = rng.binomial(n, p_real)
p = tarde / n
pbar = 0.038                       # línea central de la fase de controlar
s = np.sqrt(pbar * (1 - pbar) / n)
lsc, lic = pbar + 3 * s, np.maximum(0, pbar - 3 * s)
for m in range(meses):
    marca = "  <- fuera: plan de reacción" if (
        p[m] > lsc[m]) else ""
    print(f"Mes {m + 1:>2}: {tarde[m]:>3}/{n[m]} = {p[m]:.3f}  "
          f"LSC {lsc[m]:.3f}{marca}")

fig, ax = plt.subplots(figsize=(6.5, 2.7))
k = np.arange(1, meses + 1)
ax.plot(k, 100 * p, "o-", color="black", ms=3.5, lw=0.8, mfc="white")
ax.step(k, 100 * lsc, where="mid", color="0.3", ls="--", lw=0.8)
ax.step(k, 100 * lic, where="mid", color="0.3", ls="--", lw=0.8)
ax.axhline(100 * pbar, color="0.3", lw=0.8)
fuera = p > lsc
ax.plot(k[fuera], 100 * p[fuera], "s", color="black", ms=6)
ax.annotate("personal nuevo\nsin capacitar", (9, 100 * p[8]),
            (9.35, 100 * p[8]), fontsize=6.5, va="center")
ax.set_xlabel("mes después del cierre del proyecto", fontsize=7)
ax.set_ylabel("resultados entregados tarde (%)", fontsize=7)
ax.set_xticks(k)
ax.tick_params(labelsize=6.5)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap35_seguimiento.png", dpi=300)
