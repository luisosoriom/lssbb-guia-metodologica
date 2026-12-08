"""Capítulo 21. Correlación y regresión lineal simple: diferencia de color
(ΔE) de 40 lotes teñidos frente a la dureza del agua (ppm de CaCO3).
Calcula r de Pearson y de Spearman, la recta, R², la prueba de la
pendiente y los intervalos de confianza y de predicción en 150 ppm.
Caso: tintorería de una planta textil."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import statsmodels.formula.api as smf
from scipy import stats

rng = np.random.default_rng(21)
dureza = rng.uniform(40, 200, 40).round(0)
de = (0.22 + 0.0052 * dureza + rng.normal(0, 0.11, 40)).round(2)
df = pd.DataFrame({"dureza": dureza, "de": de})

# 1. Correlación
r, p_r = stats.pearsonr(df.dureza, df.de)
rho, p_rho = stats.spearmanr(df.dureza, df.de)
print(f"Pearson r = {r:.3f} (p = {p_r:.1e});  "
      f"Spearman rho = {rho:.3f} (p = {p_rho:.1e})")

# 2. Regresión por mínimos cuadrados
m = smf.ols("de ~ dureza", data=df).fit()
b0, b1 = m.params
print(f"Recta: ΔE = {b0:.3f} + {b1:.5f} × dureza")
print(f"R² = {m.rsquared:.3f}   s = {np.sqrt(m.mse_resid):.3f}   "
      f"F = {m.fvalue:.1f} (p = {m.f_pvalue:.1e})")
print(f"Pendiente: t = {m.tvalues['dureza']:.2f}, "
      f"IC 95 % = [{m.conf_int().loc['dureza', 0]:.5f}, "
      f"{m.conf_int().loc['dureza', 1]:.5f}]")
print(f"Cada 10 ppm de dureza agregan {10 * b1:.3f} unidades de ΔE")

# 3. Intervalos de confianza (media) y de predicción (un lote) en 150 ppm
pr = m.get_prediction(pd.DataFrame({"dureza": [150]})).summary_frame()
print(f"En 150 ppm: ΔE estimado = {pr['mean'].iloc[0]:.3f}")
print(f"  IC 95 % de la media: [{pr['mean_ci_lower'].iloc[0]:.3f}, "
      f"{pr['mean_ci_upper'].iloc[0]:.3f}]")
print(f"  IP 95 % de un lote:  [{pr['obs_ci_lower'].iloc[0]:.3f}, "
      f"{pr['obs_ci_upper'].iloc[0]:.3f}]")

# 4. Dureza máxima para que un lote quede bajo ΔE = 1.0 (límite del IP)
xs = pd.DataFrame({"dureza": np.linspace(40, 200, 161)})
b = m.get_prediction(xs).summary_frame()
d_max = xs.dureza[b.obs_ci_upper < 1.0].max()
print(f"Dureza máxima con el IP 95 % bajo ΔE = 1.0: {d_max:.0f} ppm")

# 5. Gráfico: datos, recta y bandas
fig, ax = plt.subplots(1, 2, figsize=(7, 2.8))
ax[0].scatter(df.dureza, df.de, s=10, color="black")
ax[0].plot(xs.dureza, b["mean"], color="black", lw=1.2, label="recta")
ax[0].fill_between(xs.dureza, b.mean_ci_lower, b.mean_ci_upper,
                   color="0.6", label="IC 95 % (media)")
ax[0].plot(xs.dureza, b.obs_ci_lower, "k--", lw=0.8,
           label="IP 95 % (un lote)")
ax[0].plot(xs.dureza, b.obs_ci_upper, "k--", lw=0.8)
ax[0].axhline(1.0, color="black", ls=":", lw=0.8)
ax[0].text(42, 1.02, "límite del cliente: ΔE = 1.0", fontsize=6.5)
ax[0].axvline(d_max, color="black", ls=":", lw=0.8)
ax[0].text(d_max + 2, 0.22, f"{d_max:.0f} ppm", fontsize=6.5)
ax[0].set_xlabel("dureza del agua (ppm de CaCO3)", fontsize=7)
ax[0].set_ylabel("ΔE", fontsize=7)
ax[0].legend(fontsize=6, frameon=False, loc="lower right")
ax[0].set_title("(a) Recta con IC e IP", fontsize=7.5)
ax[1].scatter(m.fittedvalues, m.resid, s=10, color="black")
ax[1].axhline(0, color="black", lw=0.8)
ax[1].set_xlabel("valor ajustado de ΔE", fontsize=7)
ax[1].set_ylabel("residuo", fontsize=7)
ax[1].set_title("(b) Residuos frente a ajustados", fontsize=7.5)
for a in ax:
    a.tick_params(labelsize=6.5)
    a.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap21_regresion_simple.png", dpi=300)
