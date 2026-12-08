"""Capítulo 23. Teorema central del límite, error estándar e intervalo de
confianza: tiempos de espera en las cajas de un supermercado (muy
asimétricos). Muestra cómo se vuelve normal la distribución de la media
al crecer n y calcula el intervalo de confianza con una muestra de 60.
Caso: cadena de supermercados."""
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

rng = np.random.default_rng(23)
mu, sigma = 6.2, 4.0                          # minutos
s_log = np.sqrt(np.log(1 + (sigma / mu) ** 2))
m_log = np.log(mu) - s_log ** 2 / 2


def espera(size):
    return rng.lognormal(m_log, s_log, size)


# 1. Distribución de la media para n = 1, 5 y 30 (20 000 muestras cada una)
print(f"{'n':>3}{'media de medias':>17}{'EE teórico':>12}"
      f"{'EE observado':>14}{'asimetría':>11}")
medias = {}
for n in (1, 5, 30):
    medias[n] = espera((20000, n)).mean(axis=1)
    print(f"{n:>3}{medias[n].mean():>17.2f}{sigma / np.sqrt(n):>12.2f}"
          f"{medias[n].std(ddof=1):>14.2f}"
          f"{stats.skew(medias[n]):>11.2f}")

# 2. Intervalo de confianza de la media con una muestra de 60 clientes
x = espera(60)
xb, s, n = x.mean(), x.std(ddof=1), len(x)
ee = s / np.sqrt(n)
t = stats.t.ppf(0.975, n - 1)
print(f"\nMuestra de {n}: media = {xb:.2f} min, s = {s:.2f}, "
      f"EE = {ee:.2f}")
print(f"IC 95 % de la media: [{xb - t * ee:.2f}, {xb + t * ee:.2f}] min "
      f"(t = {t:.3f})")

# 3. Gráfico: la distribución de la media se angosta y se vuelve normal
fig, ax = plt.subplots(1, 3, figsize=(7, 2.5), sharex=True)
for a, n in zip(ax, (1, 5, 30)):
    a.hist(medias[n], bins=np.linspace(0, 20, 61), density=True,
           color="0.75", edgecolor="black", lw=0.3)
    g = np.linspace(0, 20, 300)
    a.plot(g, stats.norm.pdf(g, mu, sigma / np.sqrt(n)), color="black",
           lw=1, ls="--")
    a.axvline(mu, color="black", lw=0.8)
    a.set_title(f"n = {n}: EE = {sigma / np.sqrt(n):.2f} min", fontsize=7.5)
    a.set_yticks([])
    a.tick_params(labelsize=6.5)
    a.spines[["top", "right", "left"]].set_visible(False)
ax[1].set_xlabel("media del tiempo de espera (min)", fontsize=7)
fig.tight_layout()
fig.savefig("cap23_tcl.png", dpi=300)
