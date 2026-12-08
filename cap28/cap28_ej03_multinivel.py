"""Capítulo 28. Factorial multinivel 3 × 2 con tres réplicas: remoción
de manchas (%) según el tipo de tela (algodón, mezcla, poliéster) y el
programa de lavado (estándar, intensivo). Caso: lavandería industrial."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import statsmodels.formula.api as smf
from statsmodels.stats.anova import anova_lm

rng = np.random.default_rng(11)
media = {("algodón", "estándar"): 86, ("algodón", "intensivo"): 90,
         ("mezcla", "estándar"): 84, ("mezcla", "intensivo"): 89,
         ("poliéster", "estándar"): 88, ("poliéster", "intensivo"): 88.5}
df = pd.DataFrame([(t, p, round(m + rng.normal(0, 1.1), 1))
                   for (t, p), m in media.items() for _ in range(3)],
                  columns=["tela", "programa", "rem"])
df = df.sample(frac=1, random_state=11)        # orden aleatorio de corridas

mod = smf.ols("rem ~ C(tela) * C(programa)", df).fit()
tab = anova_lm(mod, typ=2)
tab.index = ["tela", "programa", "tela × programa", "error"]
print(tab[["df", "sum_sq", "F", "PR(>F)"]].round(4).to_string())
print(f"R² = {mod.rsquared:.3f}")
tabla = df.pivot_table("rem", "tela", "programa").round(2)
tabla["ganancia del intensivo"] = tabla["intensivo"] - tabla["estándar"]
print(tabla.to_string())

fig, ax = plt.subplots(figsize=(7, 2.6))
for p, ls, mk in (("estándar", "--", "s"), ("intensivo", "-", "o")):
    m = df[df.programa == p].groupby("tela")["rem"].mean()
    ax.plot(m.index, m.values, marker=mk, ls=ls, color="black", ms=4,
            mfc="white" if p == "estándar" else "black",
            label=f"programa {p}")
ax.set_xlabel("tipo de tela", fontsize=7)
ax.set_ylabel("remoción media (%)", fontsize=7)
ax.legend(fontsize=6.5, frameon=False)
ax.tick_params(labelsize=6.5)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap28_multinivel.png", dpi=300)
