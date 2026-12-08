"""Capítulo 21. Regresión logística binaria: rechazo del lote por el
cliente (1 = rechazado) frente a la dureza del agua y el turno de
noche. Calcula los coeficientes, las razones de momios, la probabilidad
de rechazo y el porcentaje de lotes bien clasificados.
Caso: tintorería de una planta textil."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import statsmodels.formula.api as smf

rng = np.random.default_rng(3)
n = 200
df = pd.DataFrame({"dureza": rng.uniform(40, 200, n).round(0),
                   "noche": rng.integers(0, 2, n)})
logit = -6.0 + 0.035 * df.dureza + 0.9 * df.noche
df["rechazo"] = rng.binomial(1, 1 / (1 + np.exp(-logit)))
print(f"Lotes rechazados: {df.rechazo.sum()} de {n}")

# 1. Ajuste por máxima verosimilitud
m = smf.logit("rechazo ~ dureza + noche", data=df).fit(disp=0)
print(m.summary2().tables[1].iloc[:, [0, 1, 3]].round(4).to_string())
print(f"Pseudo R² (McFadden) = {m.prsquared:.3f};  prueba de razón de "
      f"verosimilitud: p = {m.llr_pvalue:.1e}")

# 2. Razones de momios
rm_10 = np.exp(10 * m.params["dureza"])
rm_noche = np.exp(m.params["noche"])
print(f"Razón de momios por cada 10 ppm de dureza: {rm_10:.2f}")
print(f"Razón de momios del turno de noche:        {rm_noche:.2f}")

# 3. Probabilidad de rechazo en cuatro escenarios
esc = pd.DataFrame({"dureza": [60, 60, 160, 160], "noche": [0, 1, 0, 1]})
esc["p_rechazo"] = m.predict(esc).round(3)
print(esc.to_string(index=False))

# 4. Clasificación con punto de corte 0.5
pred = (m.predict(df) >= 0.5).astype(int)
tabla = pd.crosstab(df.rechazo, pred, rownames=["real"],
                    colnames=["predicho"])
print(tabla.to_string())
print(f"Bien clasificados: {100 * (pred == df.rechazo).mean():.1f} %")

# 5. Gráfico: curvas de probabilidad por turno
xs = np.linspace(40, 200, 200)
fig, ax = plt.subplots(figsize=(7, 2.8))
for t, ls, et in [(0, "-", "día"), (1, "--", "noche")]:
    p = m.predict(pd.DataFrame({"dureza": xs, "noche": t}))
    ax.plot(xs, p, color="black", ls=ls, lw=1.2, label=f"turno de {et}")
    d = df[df.noche == t]
    jit = rng.uniform(-0.03, 0.03, len(d))
    ax.scatter(d.dureza, d.rechazo + jit + (0.06 if t else -0.06),
               s=6, color="black" if t else "0.55",
               label=f"lotes de {et} (0 = aceptado, 1 = rechazado)")
ax.axhline(0.5, color="black", ls=":", lw=0.8)
ax.set_xlabel("dureza del agua (ppm de CaCO3)", fontsize=7)
ax.set_ylabel("probabilidad de rechazo", fontsize=7)
ax.legend(fontsize=6.5, frameon=False, loc="upper left",
          bbox_to_anchor=(0, 0.9))
ax.tick_params(labelsize=6.5)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap21_regresion_logistica.png", dpi=300)
