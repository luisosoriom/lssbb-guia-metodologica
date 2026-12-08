"""Capítulo 28. Experimento de un factor en bloques completos al azar:
remoción de manchas (%) con cuatro dosis de detergente, probadas en las
cinco lavadoras de la planta (bloques). Caso: lavandería industrial."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import statsmodels.formula.api as smf
from statsmodels.stats.anova import anova_lm

rng = np.random.default_rng(28)
dosis = {"6 g/kg": 0.0, "8 g/kg": 2.5, "10 g/kg": 4.0, "12 g/kg": 4.3}
lav = {"L1": -3.0, "L2": 1.0, "L3": 2.5, "L4": -1.0, "L5": 0.5}
df = pd.DataFrame([(d, l, round(80 + ed + el + rng.normal(0, 1.0), 1))
                   for d, ed in dosis.items() for l, el in lav.items()],
                  columns=["dosis", "lavadora", "rem"])

# 1. Con bloques y, para comparar, sin bloques
con = anova_lm(smf.ols("rem ~ C(dosis) + C(lavadora)", df).fit())
sin = anova_lm(smf.ols("rem ~ C(dosis)", df).fit())
con.index = ["dosis", "lavadora", "error"]
sin.index = ["dosis", "error"]
print("Con bloques:")
print(con[["df", "sum_sq", "F", "PR(>F)"]].round(4).to_string())
print("\nSin bloques (la lavadora queda en el error):")
print(sin[["df", "sum_sq", "F", "PR(>F)"]].round(4).to_string())
print("\nMedias por dosis:")
print(df.groupby("dosis", sort=False)["rem"].mean().round(2).to_string())

# 2. Gráfico: cada lavadora es una línea; las dosis se comparan dentro
fig, ax = plt.subplots(figsize=(7, 2.7))
estilos = ["-", "--", ":", "-.", (0, (1, 3))]
for (l, g), ls in zip(df.groupby("lavadora"), estilos):
    ax.plot(g["dosis"], g["rem"], marker="o", ms=3, color="0.45", ls=ls,
            lw=0.9, label=l)
m = df.groupby("dosis", sort=False)["rem"].mean()
ax.plot(m.index, m.values, "s-", color="black", lw=2, ms=5,
        label="media")
ax.set_xlabel("dosis de detergente", fontsize=7)
ax.set_ylabel("remoción de manchas (%)", fontsize=7)
ax.legend(fontsize=6.5, frameon=False, ncol=6, loc="upper left")
ax.set_ylim(74, 92)
ax.tick_params(labelsize=6.5)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap28_bloques.png", dpi=300)
