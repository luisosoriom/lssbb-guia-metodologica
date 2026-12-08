"""Capítulo 24. ANOVA de dos factores con interacción: recuperación (%)
de una planta de flotación con 3 reactivos colectores × 3 niveles de pH
× 4 réplicas. Son los mismos datos del libro de cálculo del anexo G
(LSSBB_AnexoG_ANOVA_Dos_Factores.xlsx). Caso: minería."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import statsmodels.formula.api as smf
from statsmodels.stats.anova import anova_lm
from statsmodels.stats.multicomp import pairwise_tukeyhsd
from scipy import stats

rng = np.random.default_rng(15)                # misma semilla del anexo G
A = {"R1": 0, "R2": 2.5, "R3": 1.0}
B = {"8": -1.5, "9": 1.0, "10": 0.0}
AB = {("R2", "10"): -2.5, ("R3", "8"): 1.0}
filas = []
for a in A:
    for b in B:
        for _ in range(4):
            y = 85 + A[a] + B[b] + AB.get((a, b), 0) + rng.normal(0, 1.0)
            filas.append((a, b, round(y, 1)))
df = pd.DataFrame(filas, columns=["reactivo", "pH", "rec"])

# 1. Tabla ANOVA con interacción
mod = smf.ols("rec ~ C(reactivo) * C(pH)", data=df).fit()
tabla = anova_lm(mod, typ=2)
tabla["CM"] = tabla["sum_sq"] / tabla["df"]
tabla.index = ["reactivo", "pH", "reactivo × pH", "error"]
tabla.columns = ["SC", "gl", "F", "p", "CM"]
print(tabla[["gl", "SC", "CM", "F", "p"]].round(4).to_string())
print(f"R² = {mod.rsquared:.3f}")

# 2. Supuestos: normalidad de residuos y Levene (Brown-Forsythe)
grupos = [g["rec"].values for _, g in df.groupby(["reactivo", "pH"])]
print(f"Shapiro-Wilk residuos: p = {stats.shapiro(mod.resid).pvalue:.3f}")
print(f"Levene (mediana):      p = "
      f"{stats.levene(*grupos, center='median').pvalue:.3f}")

# 3. Tukey sobre las 9 combinaciones (la interacción es significativa)
df["combo"] = df["reactivo"] + "-pH" + df["pH"]
tk = pairwise_tukeyhsd(df["rec"], df["combo"])
medias = df.groupby("combo")["rec"].mean().sort_values(ascending=False)
print(medias.round(2).head(3).to_string())
mejor = medias.index[0]
r = pd.DataFrame(tk.summary().data[1:], columns=tk.summary().data[0])
r = r[(r.group1 == mejor) | (r.group2 == mejor)]
print(f"{mejor} difiere de {int(r.reject.sum())} de las otras 8 "
      f"combinaciones")

# 4. Gráfico de interacción
fig, ax = plt.subplots(figsize=(7, 2.8))
estilos = {"R1": ("o", "-"), "R2": ("s", "--"), "R3": ("^", ":")}
m = df.groupby(["reactivo", "pH"])["rec"].mean().unstack()[["8", "9", "10"]]
for a in m.index:
    ax.plot(["8", "9", "10"], m.loc[a], marker=estilos[a][0],
            ls=estilos[a][1], color="black", ms=4, lw=1.1, label=a)
ax.set_xlabel("pH del baño", fontsize=7)
ax.set_ylabel("recuperación media (%)", fontsize=7)
ax.legend(fontsize=6.5, frameon=False, title="reactivo",
          title_fontsize=6.5, loc="lower center", ncol=3)
ax.tick_params(labelsize=6.5)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap24_interaccion.png", dpi=300)
