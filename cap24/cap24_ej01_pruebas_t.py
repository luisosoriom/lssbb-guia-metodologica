"""Capítulo 24. Pruebas t y F en una planta de flotación: (1) t de una
muestra contra la meta de recuperación, (2) t pareada entre el laboratorio
de la planta y uno externo, (3) F de varianzas y t de Welch entre los dos
bancos de celdas. Caso: minería."""
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

rng = np.random.default_rng(24)

# 1. ¿La recuperación media de 20 turnos alcanza la meta de 86 %?
rec = rng.normal(85.3, 1.6, 20).round(1)
t1 = stats.ttest_1samp(rec, 86, alternative="less")
print(f"(1) media = {rec.mean():.2f} %, s = {rec.std(ddof=1):.2f}; "
      f"t = {t1.statistic:.2f}, p (una cola) = {t1.pvalue:.4f}")

# 2. Ley de cobre (%) de 12 muestras medidas por los dos laboratorios
real = rng.normal(24, 1.5, 12)
lab_planta = (real + 0.35 + rng.normal(0, 0.15, 12)).round(2)
lab_ext = (real + rng.normal(0, 0.15, 12)).round(2)
d = lab_planta - lab_ext
t2 = stats.ttest_rel(lab_planta, lab_ext)
t2i = stats.ttest_ind(lab_planta, lab_ext)
print(f"(2) diferencia media = {d.mean():.3f} puntos; pareada: "
      f"t = {t2.statistic:.2f}, p = {t2.pvalue:.4f}")
print(f"    (si se tratara mal como independientes: p = {t2i.pvalue:.3f})")

# 3. Recuperación de los bancos de celdas A y B (turnos distintos)
banco_a = rng.normal(85.0, 1.0, 15).round(1)
banco_b = rng.normal(86.2, 2.0, 18).round(1)
F = banco_b.var(ddof=1) / banco_a.var(ddof=1)
pF = 2 * stats.f.sf(F, len(banco_b) - 1, len(banco_a) - 1)
lev = stats.levene(banco_a, banco_b, center="median")
w = stats.ttest_ind(banco_b, banco_a, equal_var=False)
ic = w.confidence_interval(0.95)
print(f"(3) s_A = {banco_a.std(ddof=1):.2f}, s_B = "
      f"{banco_b.std(ddof=1):.2f}; F = {F:.2f}, p = {pF:.4f}; "
      f"Levene p = {lev.pvalue:.4f}")
print(f"    Welch: B − A = {banco_b.mean() - banco_a.mean():.2f} puntos, "
      f"t = {w.statistic:.2f}, p = {w.pvalue:.4f}")
print(f"    IC 95 % de la diferencia: {ic.low:.2f} a {ic.high:.2f}")

# 4. Gráfico: diferencias pareadas y comparación de los bancos
fig, ax = plt.subplots(1, 2, figsize=(7, 2.6))
ax[0].plot(range(1, 13), d, "o-", color="black", ms=3, lw=0.8)
ax[0].axhline(0, color="black", lw=0.6, ls="--")
ax[0].axhline(d.mean(), color="0.5", lw=1)
ax[0].text(12.3, d.mean(), "media", fontsize=6.5, va="center")
ax[0].set_xlabel("muestra", fontsize=7)
ax[0].set_ylabel("planta − externo (puntos de ley)", fontsize=7)
ax[0].set_title("(a) Diferencias pareadas", fontsize=7.5)
ax[1].boxplot([banco_a, banco_b], widths=0.45,
              medianprops=dict(color="black"))
ax[1].set_xticks([1, 2], ["banco A", "banco B"])
ax[1].set_ylabel("recuperación (%)", fontsize=7)
ax[1].set_title("(b) Bancos de celdas", fontsize=7.5)
for a in ax:
    a.tick_params(labelsize=6.5)
    a.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap24_pruebas_t.png", dpi=300)
