"""Capítulo 38. Fase de controlar: merma antes y después, carta de
individuales y rangos móviles con los límites del proceso mejorado y
beneficio anual. Caso: cervecería, línea 3."""
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt

antes = np.random.default_rng(66).normal(2.80, 0.35, 60).round(2)
despues = np.random.default_rng(3804).normal(1.45, 0.20, 40).round(2)
t, p = stats.ttest_ind(antes, despues, equal_var=False)
print(f"Antes {antes.mean():.2f} %  después {despues.mean():.2f} %  "
      f"Welch p = {p:.1e}")
mr = np.abs(np.diff(despues))
lc, mrb = despues.mean(), mr.mean()
lsc, lic = lc + 2.66 * mrb, max(0, lc - 2.66 * mrb)
fuera = np.sum((despues > lsc) | (despues < lic))
print(f"Carta I: LC {lc:.2f}  LIC {lic:.2f}  LSC {lsc:.2f}  "
      f"puntos fuera: {fuera}")
print(f"Carta MR: MR medio {mrb:.3f}  LSC {3.267 * mrb:.3f}")
hl, costo, inversion = 620_000, 60, 140_000
ahorro = hl * (antes.mean() - despues.mean()) / 100 * costo
print(f"Ahorro anual: {ahorro:,.0f} USD".replace(",", " "))
print(f"Recuperación de la inversión: {12 * inversion / ahorro:.1f} meses")

fig, ax = plt.subplots(figsize=(7, 2.8))
x1, x2 = np.arange(1, 61), np.arange(61, 101)
ax.plot(x1, antes, "o-", color="0.6", ms=2.5, lw=0.7)
ax.plot(x2, despues, "o-", color="black", ms=2.5, lw=0.7)
for v, est in ((lc, "-"), (lsc, "--"), (lic, "--")):
    ax.hlines(v, 61, 100, color="black", ls=est, lw=0.8)
ax.text(101, lsc, f"LSC {lsc:.2f}", fontsize=6.5, va="center")
ax.text(101, lc, f"LC {lc:.2f}", fontsize=6.5, va="center")
ax.text(101, lic, f"LIC {lic:.2f}", fontsize=6.5, va="center")
ax.hlines(antes.mean(), 1, 60, color="0.5", ls="--", lw=0.8)
ax.text(2, 3.85, f"antes: {antes.mean():.2f} %", fontsize=7,
        color="0.35")
ax.axvline(60.5, color="0.7", lw=0.6)
ax.set_xlabel("día", fontsize=7)
ax.set_ylabel("merma (%)", fontsize=7)
ax.set_xlim(0, 112)
ax.tick_params(labelsize=6.5)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap38_controlar.png", dpi=300)
