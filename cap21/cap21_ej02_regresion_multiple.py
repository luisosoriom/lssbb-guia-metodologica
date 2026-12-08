"""Capítulo 21. Regresión múltiple: ΔE de 60 lotes frente a la dureza del
agua, la conductividad, la temperatura del baño y el pH. Revisa la
multicolinealidad (VIF), selecciona variables, diagnostica los residuos,
aplica Box-Cox a la respuesta y predice ΔE con el agua ablandada.
Caso: tintorería de una planta textil."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import statsmodels.formula.api as smf
from scipy import stats
from statsmodels.stats.outliers_influence import variance_inflation_factor
from statsmodels.stats.stattools import durbin_watson

rng = np.random.default_rng(9)
n = 60
dureza = rng.uniform(40, 200, n)
df = pd.DataFrame({
    "dureza": dureza.round(0),
    "cond": (2.1 * dureza + rng.normal(0, 25, n)).round(0),   # µS/cm
    "temp": rng.uniform(94, 100, n).round(1),                  # °C
    "ph": rng.uniform(5.5, 7.0, n).round(2)})
log_de = -2.5 + 0.0095 * df.dureza + 0.18 * df.ph + rng.normal(0, 0.22, n)
df["de"] = np.exp(log_de).round(2)

# 1. Multicolinealidad: VIF de cada X
X = df[["dureza", "cond", "temp", "ph"]].assign(const=1)
for i, c in enumerate(X.columns[:-1]):
    print(f"VIF {c:<7}= {variance_inflation_factor(X.values, i):6.1f}")

# 2. Modelo sin la conductividad (repite la información de la dureza)
m1 = smf.ols("de ~ dureza + temp + ph", data=df).fit()
print("\nModelo lineal en ΔE:")
print(m1.summary2().tables[1].iloc[:, [0, 3]].round(4).to_string())

# 3. Box-Cox de la respuesta: ¿conviene transformar ΔE?
_, lam = stats.boxcox(df.de)
print(f"\nBox-Cox: lambda = {lam:.2f} (cerca de 0: logaritmo)")

# 4. Modelo final en log(ΔE) sin la temperatura (no significativa)
m2 = smf.ols("np.log(de) ~ dureza + ph", data=df).fit()
print("\nModelo final en log(ΔE):")
print(m2.summary2().tables[1].iloc[:, [0, 3]].round(4).to_string())
print(f"R² ajustado: lineal = {m1.rsquared_adj:.3f};  "
      f"log = {m2.rsquared_adj:.3f}")
print(f"Durbin-Watson = {durbin_watson(m2.resid):.2f};  Shapiro-Wilk "
      f"de los residuos: p = {stats.shapiro(m2.resid).pvalue:.2f}")

# 5. Predicción con el agua ablandada (60 ppm) y pH 6.0
nuevo = pd.DataFrame({"dureza": [60], "ph": [6.0]})
pr = np.exp(m2.get_prediction(nuevo).summary_frame())
print(f"\nCon 60 ppm y pH 6.0: ΔE = {pr['mean'].iloc[0]:.2f};  IP 95 % de "
      f"un lote = [{pr.obs_ci_lower.iloc[0]:.2f}, "
      f"{pr.obs_ci_upper.iloc[0]:.2f}]")

# 6. Gráfico de residuos: lineal frente a logarítmico
fig, ax = plt.subplots(1, 3, figsize=(7, 2.4))
ax[0].scatter(m1.fittedvalues, m1.resid, s=8, color="black")
ax[0].set_title("(a) Lineal: forma de embudo", fontsize=7.5)
ax[0].set_xlabel("ΔE ajustado", fontsize=7)
ax[1].scatter(m2.fittedvalues, m2.resid, s=8, color="black")
ax[1].set_title("(b) log(ΔE): varianza pareja", fontsize=7.5)
ax[1].set_xlabel("log(ΔE) ajustado", fontsize=7)
for a in ax[:2]:
    a.axhline(0, color="black", lw=0.8)
    a.set_ylabel("residuo", fontsize=7)
(q, v), (pend, orig, _) = stats.probplot(m2.resid)
ax[2].scatter(q, v, s=8, color="black")
ax[2].plot(q, orig + pend * q, color="black", lw=0.8)
ax[2].set_title("(c) Normalidad de (b)", fontsize=7.5)
ax[2].set_xlabel("cuantil normal teórico", fontsize=7)
for a in ax:
    a.tick_params(labelsize=6.5)
    a.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap21_regresion_multiple.png", dpi=300)
