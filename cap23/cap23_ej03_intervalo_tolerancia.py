"""Capítulo 23. Intervalo de confianza, de predicción y de tolerancia:
peso de los panes de molde de la panadería propia (declarado: 500 g).
Factor k de Howe (1969) y límite no paramétrico. Caso: supermercados."""
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

rng = np.random.default_rng(7)
x = rng.normal(512, 4.5, 40)                  # gramos, 40 panes
n, xb, s = len(x), x.mean(), x.std(ddof=1)
nu = n - 1
print(f"n = {n}, media = {xb:.1f} g, s = {s:.2f} g")

# 1. Intervalo de confianza para la media y de predicción (95 %)
t = stats.t.ppf(0.975, nu)
ic = t * s / np.sqrt(n)
ip = t * s * np.sqrt(1 + 1 / n)
print(f"IC 95 % de la media:  {xb - ic:.1f} a {xb + ic:.1f} g")
print(f"IP 95 % (próximo pan): {xb - ip:.1f} a {xb + ip:.1f} g")

# 2. Tolerancia: 95 % de confianza de cubrir el 99 % de los panes
p, conf = 0.99, 0.95
z = stats.norm.ppf((1 + p) / 2)
k2 = z * np.sqrt(nu * (1 + 1 / n) / stats.chi2.ppf(1 - conf, nu))
print(f"IT 95/99 bilateral (k = {k2:.3f}): "
      f"{xb - k2 * s:.1f} a {xb + k2 * s:.1f} g")
zp = stats.norm.ppf(p)                         # unilateral, factor exacto
k1 = stats.nct.ppf(conf, nu, zp * np.sqrt(n)) / np.sqrt(n)
print(f"Límite inferior 95/99 (k = {k1:.3f}): {xb - k1 * s:.1f} g "
      f"-> {'cumple' if xb - k1 * s >= 500 else 'NO cumple'} 500 g")

# 3. No paramétrico: con el mínimo de n datos, confianza de cubrir 99 %
print(f"Mínimo de {n} panes como límite: confianza {1 - p ** n:.0%}")
print(f"Panes necesarios para 95 %: "
      f"{int(np.ceil(np.log(1 - conf) / np.log(p)))}")

# 4. Gráfico: los tres intervalos sobre los datos
fig, ax = plt.subplots(figsize=(7, 2.6))
ax.plot(x, rng.uniform(-0.25, 0.25, n), "o", ms=3, mfc="0.7",
        mec="black", mew=0.4)
filas = [(1.5, ic, "IC 95 % de la media"),
         (2.5, ip, "IP 95 % del próximo pan"),
         (3.5, k2 * s, "IT 95/99 de la población")]
for y, h, et in filas:
    ax.errorbar(xb, y, xerr=h, fmt="s", color="black", ms=3, capsize=3,
                lw=1)
    ax.text(xb + h + 0.6, y, et, va="center", fontsize=6.5)
ax.axvline(500, color="black", ls="--", lw=0.8)
ax.text(500.3, 4.1, "peso declarado 500 g", fontsize=6.5)
ax.set_yticks([])
ax.set_ylim(-0.6, 4.4)
ax.set_xlim(494, 538)
ax.set_xlabel("peso del pan (g)", fontsize=7)
ax.tick_params(labelsize=6.5)
ax.spines[["top", "right", "left"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap23_tolerancia.png", dpi=300)
