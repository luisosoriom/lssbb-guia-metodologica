"""Capítulo 38. Fase de analizar: merma por espuma frente a la
temperatura de la cerveza en la llenadora (regresión) y por turno
(ANOVA de un factor). Caso: cervecería, línea 3."""
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt

rng = np.random.default_rng(3802)
temp = rng.uniform(1.5, 4.5, 60).round(1)          # °C en la llenadora
turno = np.tile(["mañana", "tarde", "noche"], 20)
temp[turno == "tarde"] += 0.6                      # tanque más caliente
espuma = (0.30 + 0.28 * temp + rng.normal(0, 0.08, 60)).round(3)

r = stats.linregress(temp, espuma)
print(f"Espuma (%) = {r.intercept:.3f} + {r.slope:.3f} × T   "
      f"R² = {r.rvalue**2:.2f}  p = {r.pvalue:.1e}")
print(f"Cada °C adicional cuesta {r.slope:.2f} puntos de merma")
grupos = [espuma[turno == t] for t in ("mañana", "tarde", "noche")]
f, p = stats.f_oneway(*grupos)
print(f"ANOVA por turno: F = {f:.2f}, p = {p:.3f}")
for t, g in zip(("mañana", "tarde", "noche"), grupos):
    print(f"  {t:<7} espuma {g.mean():.3f} %   T media "
          f"{temp[turno == t].mean():.2f} °C")
res = espuma - (r.intercept + r.slope * temp)
gr = [res[turno == t] for t in ("mañana", "tarde", "noche")]
f2, p2 = stats.f_oneway(*gr)
print(f"ANOVA de los residuos por turno: F = {f2:.2f}, p = {p2:.3f}")

fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.2, 2.8))
for t, mk in (("mañana", "o"), ("tarde", "s"), ("noche", "^")):
    m = turno == t
    a1.plot(temp[m], espuma[m], mk, color="black", mfc="white", ms=3.5,
            label=t)
xx = np.linspace(1.5, 5.1, 10)
a1.plot(xx, r.intercept + r.slope * xx, color="black", lw=1)
a1.set_xlabel("temperatura en la llenadora (°C)", fontsize=7)
a1.set_ylabel("merma por espuma (%)", fontsize=7)
a1.legend(fontsize=6, frameon=False)
a1.set_title("(a) la temperatura explica la espuma", fontsize=7.5)
a2.boxplot(gr, tick_labels=["mañana", "tarde", "noche"], widths=0.5,
           medianprops=dict(color="black"))
a2.axhline(0, color="0.6", lw=0.7, ls="--")
a2.set_ylabel("residuo de la regresión (%)", fontsize=7)
a2.set_title("(b) con la temperatura en cuenta,\nel turno no importa",
             fontsize=7.5)
for a in (a1, a2):
    a.tick_params(labelsize=6.5)
    a.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap38_analizar.png", dpi=300)
