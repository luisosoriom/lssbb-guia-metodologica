"""Capítulo 33. Carta P con tamaño de muestra variable y verificación de
sobredispersión (Laney, 2002). Caso: calzado de cuero, pares
rechazados por día en la inspección final."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

rng = np.random.default_rng(33)
dias = 25
n = rng.integers(380, 621, dias)                  # pares inspeccionados
p_real = np.full(dias, 0.035)
p_real[17] = 0.085                  # día 18: lote de suelas mal vulcanizado
d = rng.binomial(n, p_real)                       # pares rechazados
pd.DataFrame({"dia": range(1, dias + 1), "n": n, "rechazos": d}).to_csv(
    "cap33_rechazos.csv", index=False)

p = d / n
pbar = d.sum() / n.sum()                          # promedio ponderado
s = np.sqrt(pbar * (1 - pbar) / n)                # σ de cada día
lsc, lic = pbar + 3 * s, np.maximum(0, pbar - 3 * s)
print(f"p̄ = {d.sum()} / {n.sum()} = {pbar:.4f}")
for i in (0, 17):
    print(f"Día {i + 1:>2}: n = {n[i]}, p = {p[i]:.4f}, "
          f"límites {lic[i]:.4f} a {lsc[i]:.4f}")
fuera = np.where((p > lsc) | (p < lic))[0] + 1
print("Días fuera de control:", [int(x) for x in fuera])

# Sobredispersión: desviación estándar de los valores estandarizados
z = (p - pbar) / s
sz = np.abs(np.diff(z)).mean() / 1.128
print(f"σ de z (rango móvil) = {sz:.2f}  "
      f"(cerca de 1: la carta P clásica es adecuada)")

fig, ax = plt.subplots(figsize=(7, 2.8))
k = np.arange(1, dias + 1)
ax.plot(k, 100 * p, "o-", color="black", ms=3.5, lw=0.7, mfc="white")
ax.step(k, 100 * lsc, where="mid", color="0.3", ls="--", lw=0.8)
ax.step(k, 100 * lic, where="mid", color="0.3", ls="--", lw=0.8)
ax.axhline(100 * pbar, color="0.3", lw=0.8)
for j in fuera:
    ax.plot(j, 100 * p[j - 1], "s", color="black", ms=6)
ax.set_xlabel("día", fontsize=7)
ax.set_ylabel("pares rechazados (%)", fontsize=7)
ax.tick_params(labelsize=6.5)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap33_carta_p.png", dpi=300)
