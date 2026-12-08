"""Capítulo 23. Tamaño de muestra y potencia: (1) auditoría de etiquetas
de precio de una tienda (estudio enumerativo, proporción, población
finita) y (2) piloto para reducir el tiempo de espera en cajas (estudio
analítico, comparación de dos medias). Caso: cadena de supermercados."""
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats
from statsmodels.stats.power import TTestIndPower
from statsmodels.stats.proportion import proportion_confint

z = stats.norm.ppf(0.975)

# 1. Auditoría de etiquetas: estimar la proporción con error de ±2 %
N, p0, E = 12000, 0.08, 0.02
n0 = z ** 2 * p0 * (1 - p0) / E ** 2
n = int(np.ceil(n0 / (1 + (n0 - 1) / N)))      # corrección población finita
print(f"Etiquetas: n sin corrección = {np.ceil(n0):.0f};  "
      f"con población de {N}: n = {n}")
malas = 61                                     # resultado de la auditoría
li, ls = proportion_confint(malas, n, method="wilson")
print(f"Encontradas {malas} de {n}: p = {malas / n:.1%};  "
      f"IC 95 % (Wilson) = [{li:.1%}, {ls:.1%}]")

# 2. Piloto de cajas: detectar una reducción de 1 minuto (sigma = 4 min)
sigma, delta = 4.0, 1.0
d = delta / sigma                              # tamaño del efecto
pot = TTestIndPower()
for meta in (0.80, 0.90):
    n_g = pot.solve_power(effect_size=d, alpha=0.05, power=meta)
    print(f"Potencia {meta:.0%}: {np.ceil(n_g):.0f} clientes por grupo")
n_a_mano = 2 * (z + stats.norm.ppf(0.90)) ** 2 * sigma ** 2 / delta ** 2
print(f"Fórmula aproximada (potencia 90 %): {np.ceil(n_a_mano):.0f}")
print(f"Con 100 por grupo, la potencia sería "
      f"{pot.power(effect_size=d, nobs1=100, alpha=0.05):.0%}")

# 3. Curvas de potencia según el tamaño de muestra y la diferencia
ns = np.arange(10, 801, 10)
fig, ax = plt.subplots(figsize=(7, 2.8))
for dl, ls_ in [(0.5, ":"), (1.0, "-"), (1.5, "--")]:
    ax.plot(ns, pot.power(effect_size=dl / sigma, nobs1=ns, alpha=0.05),
            color="black", ls=ls_, lw=1.2,
            label=f"reducción real de {dl} min")
ax.axhline(0.9, color="0.5", lw=0.8)
ax.text(800, 0.91, "90 %", fontsize=6.5, va="bottom", ha="right")
ax.set_xlabel("clientes por grupo (piloto y control)", fontsize=7)
ax.set_ylabel("potencia (1 − β)", fontsize=7)
ax.set_ylim(0, 1.02)
ax.legend(fontsize=6.5, frameon=False, loc="lower right")
ax.tick_params(labelsize=6.5)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap23_potencia.png", dpi=300)
