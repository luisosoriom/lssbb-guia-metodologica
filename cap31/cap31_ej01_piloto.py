"""Capítulo 31. Evaluación de un piloto con una planta de control:
antes y después, diferencia en diferencias y contramétrica. Caso:
cartón corrugado, % de láminas rechazadas por alabeo por día."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import statsmodels.formula.api as smf
from scipy import stats

rng = np.random.default_rng(311)
n = 20                                     # días por periodo
medias = {("piloto", 0): 6.8, ("piloto", 1): 2.9,
          ("control", 0): 6.6, ("control", 1): 6.3}
filas = []
for (planta, periodo), mu in medias.items():
    de = 0.6 if (planta, periodo) == ("piloto", 1) else 0.9
    for dia, y in enumerate(rng.normal(mu, de, n), start=1):
        filas.append((planta, periodo, dia + 20 * periodo, round(y, 2)))
d = pd.DataFrame(filas, columns=["planta", "periodo", "dia", "rechazo"])
d.to_csv("cap31_piloto.csv", index=False)

tab = d.pivot_table(index="planta", columns="periodo", values="rechazo")
tab.columns = ["antes", "durante"]
tab["cambio"] = tab.durante - tab.antes
print(tab.round(2).to_string())
did = tab.loc["piloto", "cambio"] - tab.loc["control", "cambio"]
print(f"Diferencia en diferencias = {did:.2f} puntos porcentuales")

# Antes frente a durante en la planta piloto (t de Welch)
p = d[d.planta == "piloto"]
t, pv = stats.ttest_ind(p.rechazo[p.periodo == 0],
                        p.rechazo[p.periodo == 1], equal_var=False)
print(f"Planta piloto, t de Welch = {t:.2f}, valor p = {pv:.2g}")

# Diferencia en diferencias como regresión con interacción
m = smf.ols("rechazo ~ C(planta, Treatment('control')) * periodo",
            d).fit()
b = m.params.iloc[-1]
lo, hi = m.conf_int().iloc[-1]
print(f"Efecto del piloto (interacción) = {b:.2f}, "
      f"valor p = {m.pvalues.iloc[-1]:.2g}")
print(f"IC 95 % del efecto: {lo:.2f} a {hi:.2f} puntos porcentuales")

# Contramétrica: velocidad de la corrugadora (m/min) en la planta piloto
v0 = rng.normal(182, 6, n).round(1)
v1 = rng.normal(184, 6, n).round(1)
t2, pv2 = stats.ttest_ind(v1, v0, equal_var=False, alternative="less")
print(f"Velocidad: antes {v0.mean():.1f}, durante {v1.mean():.1f} m/min;"
      f" ¿bajó? valor p = {pv2:.2f}")

fig, ax = plt.subplots(figsize=(7, 2.9))
for planta, mk, mf in [("piloto", "o", "black"), ("control", "s", "white")]:
    s = d[d.planta == planta]
    ax.plot(s.dia, s.rechazo, mk + "-", color="black", ms=3.5, mfc=mf,
            lw=0.7, label=f"planta {planta}")
    for per in (0, 1):
        mu = s.rechazo[s.periodo == per].mean()
        ax.hlines(mu, 1 + 20 * per, 20 + 20 * per, colors="0.4",
                  linestyles="--", lw=0.8)
ax.axvline(20.5, color="black", lw=0.8)
ax.text(10.5, 9.3, "antes", ha="center", fontsize=7)
ax.text(30.5, 9.3, "durante el piloto", ha="center", fontsize=7)
ax.set_ylim(0, 9.8)
ax.set_xlabel("día de producción", fontsize=7)
ax.set_ylabel("láminas rechazadas (%)", fontsize=7)
ax.tick_params(labelsize=6.5)
ax.legend(fontsize=6.5, frameon=False, loc="lower left")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap31_piloto.png", dpi=300)
