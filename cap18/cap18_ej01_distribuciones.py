"""Capítulo 18. Probabilidades con las distribuciones más usadas por el
Black Belt: binomial, hipergeométrica, Poisson y normal (dos colas).
Caso: empresa de acueducto (medidores, fugas y presión de servicio)."""
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# 1. Binomial: muestra de 20 medidores, 3 % defectuosos (lote grande)
n, p = 20, 0.03
bin0 = stats.binom.pmf(0, n, p)
# 2. Hipergeométrica: lote de 200 medidores con 6 defectuosos
N, K = 200, 6
hip0 = stats.hypergeom.pmf(0, N, K, n)
# 3. Poisson: 0.8 fugas por km al año; sector de 5 km
lam = 0.8 * 5
pois_8 = stats.poisson.sf(7, lam)               # P(X >= 8)
# 4. Normal: presión de servicio, especificación de 25 a 40 psi
mu, sigma, lie, lse = 32, 3, 25, 40
p_bajo = stats.norm.cdf(lie, mu, sigma)
p_alto = stats.norm.sf(lse, mu, sigma)
print(f"Binomial        P(0 defectuosos en 20)        = {bin0:.4f}")
print(f"Hipergeométrica P(0 defectuosos en 20 de 200) = {hip0:.4f}")
print(f"Poisson         P(8 o más fugas, lambda = {lam:g}) = {pois_8:.4f}")
print(f"Normal          P(< {lie} psi) = {p_bajo:.4f}  P(> {lse} psi) = "
      f"{p_alto:.4f}\n                fuera de especificación = "
      f"{p_bajo + p_alto:.2%}")

# Gráfico: las cuatro distribuciones del caso
fig, ax = plt.subplots(2, 2, figsize=(7, 5))
k = np.arange(0, 6)
a = ax[0, 0]
a.bar(k - 0.2, stats.binom.pmf(k, n, p), 0.4, color="0.45",
      edgecolor="black", lw=0.5, label="Binomial")
a.bar(k + 0.2, stats.hypergeom.pmf(k, N, K, n), 0.4, color="white",
      edgecolor="black", lw=0.5, hatch="///", label="Hipergeométrica")
a.set_title("(a) Defectuosos en una muestra de 20", fontsize=8)
a.legend(fontsize=6.5, frameon=False)
a = ax[0, 1]
k = np.arange(0, 13)
a.bar(k, stats.poisson.pmf(k, lam), color=["0.45" if x >= 8 else "0.85"
                                           for x in k],
      edgecolor="black", lw=0.5)
a.set_title(f"(b) Fugas por año en 5 km (Poisson, λ = {lam:g})",
            fontsize=8)
a.text(9.5, 0.12, f"P(X ≥ 8)\n= {pois_8:.3f}", fontsize=7, ha="center")
a = ax[1, 0]
x = np.linspace(mu - 4 * sigma, mu + 4 * sigma, 400)
y = stats.norm.pdf(x, mu, sigma)
a.plot(x, y, color="black", lw=1)
a.fill_between(x, y, where=x <= lie, color="0.45")
a.fill_between(x, y, where=x >= lse, color="0.45")
for v, t, pr, ha in [(lie, "LIE", p_bajo, "right"),
                     (lse, "LSE", p_alto, "left")]:
    a.axvline(v, color="black", ls="--", lw=0.8)
    a.text(v + (-.4 if ha == "right" else .4), y.max() * .35,
           f"{t}\n{pr:.2%}", ha=ha, fontsize=7)
a.set_title("(c) Presión: dos colas fuera de especificación", fontsize=8)
a.set_xlabel("psi", fontsize=7)
a = ax[1, 1]
t = np.linspace(0.01, 3, 300)
for b, ls in [(0.6, ":"), (1.0, "--"), (3.0, "-")]:
    a.plot(t, stats.weibull_min.pdf(t, b), color="black", ls=ls, lw=1,
           label=f"β = {b:g}")
a.set_ylim(0, 1.6)
a.set_title("(d) Weibull: la forma β cambia la historia", fontsize=8)
a.set_xlabel("tiempo hasta la falla (escala relativa)", fontsize=7)
a.legend(fontsize=6.5, frameon=False)
for a in ax.flat:
    a.tick_params(labelsize=7)
    a.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap18_distribuciones.png", dpi=300)
