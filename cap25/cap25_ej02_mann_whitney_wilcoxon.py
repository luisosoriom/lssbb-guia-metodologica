"""Capítulo 25. Pruebas de rangos para dos grupos: (1) Mann-Whitney para
el tiempo de entrega (muy asimétrico) de dos modelos de cocina, frente a
la t de Welch, y (2) Wilcoxon de rangos con signo para el puntaje de
auditoría de 12 tiendas antes y después de una capacitación.
Caso: restaurantes."""
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

rng = np.random.default_rng(30)

# 1. Tiempo de entrega (min): cocina en la tienda frente a cocina central
tienda = rng.lognormal(np.log(32), 0.30, 25).round(1)
central = rng.lognormal(np.log(26), 0.30, 25).round(1)
central[[3, 17]] = [118.0, 95.0]               # dos pedidos con incidentes
mw = stats.mannwhitneyu(tienda, central, alternative="two-sided")
w = stats.ttest_ind(tienda, central, equal_var=False)
print(f"(1) mediana tienda = {np.median(tienda):.1f} min, central = "
      f"{np.median(central):.1f} min")
print(f"    media   tienda = {tienda.mean():.1f} min, central = "
      f"{central.mean():.1f} min")
print(f"    Mann-Whitney: U = {mw.statistic:.0f}, p = {mw.pvalue:.4f}")
print(f"    t de Welch:            p = {w.pvalue:.4f}")

# 2. Puntaje de auditoría (0-100) de 12 tiendas antes y después
antes = np.array([72, 65, 80, 58, 77, 69, 74, 61, 83, 70, 66, 75])
despues = antes + np.array([6, 9, 2, 12, -1, 5, 4, 10, 1, 7, 8, 3])
d = despues - antes
wx = stats.wilcoxon(despues, antes)
sg = stats.binomtest(int((d > 0).sum()), int((d != 0).sum()), 0.5)
print(f"(2) mediana de la mejora = {np.median(d):.1f} puntos; "
      f"{(d > 0).sum()} de 12 mejoraron")
print(f"    Wilcoxon: W = {wx.statistic:.1f}, p = {wx.pvalue:.4f}; "
      f"prueba del signo: p = {sg.pvalue:.4f}")

# 3. Gráfico
fig, ax = plt.subplots(1, 2, figsize=(7, 2.7))
for i, (x, et) in enumerate([(tienda, "en la tienda"), (central,
                                                        "central")]):
    ax[0].plot(np.full(len(x), i) + rng.uniform(-0.1, 0.1, len(x)), x,
               "o", ms=3, mfc="0.75", mec="black", mew=0.4)
    ax[0].plot([i - 0.25, i + 0.25], [np.median(x)] * 2, color="black",
               lw=1.6)
    ax[0].plot([i - 0.25, i + 0.25], [x.mean()] * 2, color="black",
               lw=0.9, ls="--")
ax[0].set_xticks([0, 1], ["cocina en la tienda", "cocina central"])
ax[0].set_ylabel("tiempo de entrega (min)", fontsize=7)
ax[0].set_title("(a) Mediana (—) y media (- -)", fontsize=7.5)
for a_, b_ in zip(antes, despues):
    ax[1].plot([0, 1], [a_, b_], "-o", color="black", ms=2.5, lw=0.6)
ax[1].set_xticks([0, 1], ["antes", "después"])
ax[1].set_xlim(-0.3, 1.3)
ax[1].set_ylabel("puntaje de auditoría", fontsize=7)
ax[1].set_title("(b) Las 12 tiendas", fontsize=7.5)
for a in ax:
    a.tick_params(labelsize=6.5)
    a.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap25_rangos_dos_grupos.png", dpi=300)
