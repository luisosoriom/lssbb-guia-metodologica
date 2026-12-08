"""Capítulo 38. Fase de mejorar: factorial 2^3 con dos réplicas en la
llenadora (temperatura, contrapresión y velocidad) para la merma por
espuma, con ANOVA y predicción. Caso: cervecería, línea 3."""
import itertools
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from statsmodels.stats.anova import anova_lm
import matplotlib.pyplot as plt

rng = np.random.default_rng(3800)
# T: temperatura 1.5 / 3.5 °C; P: contrapresión 1.8 / 2.4 bar;
# V: velocidad 85 / 100 % de la nominal. Niveles codificados -1 y +1.
d = pd.DataFrame(list(itertools.product([-1, 1], repeat=3)) * 2,
                 columns=["V", "P", "T"])
d = d.sample(frac=1, random_state=3).reset_index(drop=True)  # al azar
d["y"] = (0.80 + 0.30 * d["T"] - 0.12 * d.P - 0.08 * d["T"] * d.P
          + 0.01 * d.V + rng.normal(0, 0.05, 16)).round(3)
m = smf.ols("y ~ T * P * V", data=d).fit()
tab = anova_lm(m)
print(tab[["sum_sq", "df", "F", "PR(>F)"]].round(4).to_string())
print("\nEfectos (2 × coeficiente):")
for k, v in m.params.items():
    if k != "Intercept":
        print(f"  {k:<6} {2 * v:+.3f}")
red = smf.ols("y ~ T * P", data=d).fit()
nuevo = pd.DataFrame({"T": [-1], "P": [1]})
pr = red.get_prediction(nuevo).summary_frame(alpha=0.05)
print(f"\nModelo reducido: R² = {red.rsquared:.3f}")
print(f"Predicción con T = 1.5 °C y P = 2.4 bar: {pr['mean'][0]:.3f} %"
      f"  IP 95 % [{pr['obs_ci_lower'][0]:.3f}, "
      f"{pr['obs_ci_upper'][0]:.3f}]")
print(f"Condición actual (T 3.5, P 1.8): "
      f"{red.predict(pd.DataFrame({'T': [1], 'P': [-1]}))[0]:.3f} %")

fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.2, 2.8))
ef = (2 * m.params.drop("Intercept")).abs().sort_values()
a1.barh(range(len(ef)), ef.values, color="0.6", edgecolor="black",
        lw=0.5)
a1.set_yticks(range(len(ef)))
a1.set_yticklabels([k.replace(":", "×") for k in ef.index], fontsize=6.5)
a1.set_xlabel("|efecto| en la merma (puntos)", fontsize=7)
a1.set_title("(a) Pareto de efectos", fontsize=7.5)
for p, est in ((-1, "o--"), (1, "s-")):
    yy = [d.y[(d["T"] == t) & (d.P == p)].mean() for t in (-1, 1)]
    a2.plot([1.5, 3.5], yy, est, color="black", ms=4, lw=1,
            label=f"contrapresión {'1.8' if p < 0 else '2.4'} bar")
a2.set_xticks([1.5, 3.5])
a2.set_xlabel("temperatura (°C)", fontsize=7)
a2.set_ylabel("merma por espuma (%)", fontsize=7)
a2.legend(fontsize=6, frameon=False)
a2.set_title("(b) interacción temperatura × contrapresión", fontsize=7.5)
for a in (a1, a2):
    a.tick_params(labelsize=6.5)
    a.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap38_doe.png", dpi=300)
