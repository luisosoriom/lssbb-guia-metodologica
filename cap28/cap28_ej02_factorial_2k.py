"""Capítulo 28. Factorial 2^3 con dos réplicas: remoción de manchas (%)
según temperatura (A), tiempo de lavado (B) y dosis de blanqueador (C).
Efectos calculados con la tabla de signos y ANOVA con el modelo codificado.
Caso: lavandería industrial."""
import itertools
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import statsmodels.formula.api as smf
from statsmodels.stats.anova import anova_lm

rng = np.random.default_rng(3)
# Orden estándar (Yates): A cambia más rápido, luego B, luego C
base = pd.DataFrame([(a, b, c) for c, b, a in
                     itertools.product([-1, 1], repeat=3)],
                    columns=["A", "B", "C"])
df = pd.concat([base, base], ignore_index=True)      # dos réplicas
df["orden"] = rng.permutation(len(df)) + 1           # orden aleatorio
y = 84 + 3.0 * df.A + 1.5 * df.B + 0.2 * df.C + 1.8 * df.A * df.B
df["rem"] = (y + rng.normal(0, 1.0, len(df))).round(1)

# 1. Efecto = media con el signo + menos media con el signo −
for t in ["A", "B", "C", "AB", "AC", "BC", "ABC"]:
    df[t] = np.prod([df[x] for x in t], axis=0)
efectos = {t: df.rem[df[t] == 1].mean() - df.rem[df[t] == -1].mean()
           for t in ["A", "B", "C", "AB", "AC", "BC", "ABC"]}
print("Término   efecto   coeficiente (efecto / 2)")
for k, v in efectos.items():
    print(f"{k:<8}{v:>7.2f}{v / 2:>10.2f}")

# 2. ANOVA del modelo completo con variables codificadas (−1, +1)
mod = smf.ols("rem ~ A * B * C", df).fit()
tab = anova_lm(mod).rename(index={"Residual": "error"})
print(tab[["df", "sum_sq", "F", "PR(>F)"]].round(4).to_string())

# 3. Modelo reducido con los términos significativos
red = smf.ols("rem ~ A + B + A:B", df).fit()
print(f"Modelo reducido: ŷ = {red.params['Intercept']:.2f} "
      f"+ {red.params['A']:.2f} A + {red.params['B']:.2f} B "
      f"+ {red.params['A:B']:.2f} AB;  R² ajustado = "
      f"{red.rsquared_adj:.3f}")
print(f"Mejor esquina (A = +1, B = +1): "
      f"{red.predict(pd.DataFrame({'A': [1], 'B': [1]}))[0]:.1f} %")

# 4. Gráfico: Pareto de efectos estandarizados e interacción AB
tval = mod.tvalues.drop("Intercept").abs().sort_values()
crit = 2.306                                   # t(0.975; 8 gl del error)
fig, ax = plt.subplots(1, 2, figsize=(7, 2.7))
ax[0].barh([t.replace(":", "") for t in tval.index], tval.values,
           color="0.6", edgecolor="black", lw=0.5)
ax[0].axvline(crit, color="black", ls="--", lw=0.8)
ax[0].text(crit + 0.3, 0, "t crítico = 2.31", fontsize=6.5)
ax[0].set_xlabel("|efecto estandarizado| (t)", fontsize=7)
for b, ls, mk in ((-1, "--", "s"), (1, "-", "o")):
    m = df[df.B == b].groupby("A")["rem"].mean()
    ax[1].plot(["A bajo (60 °C)", "A alto (80 °C)"], m.values, mk,
               ls=ls, color="black", ms=4, mfc="white" if b < 0 else None,
               label=f"B {'alto (50 min)' if b == 1 else 'bajo (30 min)'}")
ax[1].set_ylabel("remoción media (%)", fontsize=7)
ax[1].legend(fontsize=6.5, frameon=False)
for a in ax:
    a.tick_params(labelsize=6.5)
    a.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap28_factorial.png", dpi=300)
