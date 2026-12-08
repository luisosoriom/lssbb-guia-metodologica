"""Capítulo 24. ANOVA de un factor con comparaciones de Tukey: recuperación
(%) con cuatro espumantes, 6 corridas de laboratorio con cada uno.
Caso: minería (flotación)."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
from statsmodels.stats.multicomp import pairwise_tukeyhsd

rng = np.random.default_rng(42)
medias_reales = {"E1": 84.5, "E2": 86.0, "E3": 84.8, "E4": 86.3}
df = pd.DataFrame([(e, round(rng.normal(m, 1.0), 1))
                   for e, m in medias_reales.items() for _ in range(6)],
                  columns=["espumante", "rec"])
g = [x["rec"].values for _, x in df.groupby("espumante")]

# 1. Tabla ANOVA calculada paso a paso
k, N = len(g), len(df)
gran = df["rec"].mean()
sc_ent = sum(len(x) * (x.mean() - gran) ** 2 for x in g)
sc_den = sum(((x - x.mean()) ** 2).sum() for x in g)
cm_ent, cm_den = sc_ent / (k - 1), sc_den / (N - k)
F = cm_ent / cm_den
p = stats.f.sf(F, k - 1, N - k)
print(f"{'Fuente':<10}{'gl':>4}{'SC':>9}{'CM':>8}{'F':>8}{'p':>9}")
print(f"{'Espumante':<10}{k - 1:>4}{sc_ent:>9.3f}{cm_ent:>8.3f}"
      f"{F:>8.2f}{p:>9.5f}")
print(f"{'Error':<10}{N - k:>4}{sc_den:>9.3f}{cm_den:>8.3f}")
print(f"{'Total':<10}{N - 1:>4}{sc_ent + sc_den:>9.3f}")
print(f"Comprobación con scipy: F = {stats.f_oneway(*g).statistic:.2f}")

# 2. Supuestos
print(f"Levene (mediana): p = "
      f"{stats.levene(*g, center='median').pvalue:.3f}")

# 3. Tukey: ¿qué espumantes difieren?
tk = pairwise_tukeyhsd(df["rec"], df["espumante"])
r = pd.DataFrame(tk.summary().data[1:], columns=tk.summary().data[0])
print(r[["group1", "group2", "meandiff", "p-adj", "reject"]]
      .to_string(index=False))

# 4. Gráfico: medias con IC 95 % (con el CM del error)
m = df.groupby("espumante")["rec"].mean()
h = stats.t.ppf(0.975, N - k) * np.sqrt(cm_den / 6)
fig, ax = plt.subplots(figsize=(7, 2.5))
ax.errorbar(m.index, m.values, yerr=h, fmt="o", color="black", ms=4,
            capsize=4, lw=1)
for i, e in enumerate(m.index):
    ax.plot([i + 0.18] * 6, g[i], "_", color="0.55", ms=7)
ax.axhline(gran, color="black", ls="--", lw=0.7)
ax.text(1.5, gran, "media general", fontsize=6.5, va="bottom")
ax.set_ylabel("recuperación (%)", fontsize=7)
ax.set_xlabel("espumante", fontsize=7)
ax.tick_params(labelsize=6.5)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap24_anova_un_factor.png", dpi=300)
