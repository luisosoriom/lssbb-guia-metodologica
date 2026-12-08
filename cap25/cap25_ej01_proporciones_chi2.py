"""Capítulo 25. Proporciones y chi-cuadrado en una cadena de comida rápida
con entrega a domicilio: (1) una proporción contra la meta, (2) dos
proporciones antes y después de una lista de verificación, (3) tabla de
contingencia de sucursal × pedido con error y (4) bondad de ajuste de
las quejas por día de la semana. Caso: restaurantes."""
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats
from statsmodels.stats.proportion import proportions_ztest

# 1. ¿Los pedidos con error superan la meta de 5 %?
x, n = 34, 400
b = stats.binomtest(x, n, 0.05, alternative="greater")
print(f"(1) p̂ = {x / n:.1%}; prueba binomial exacta: p = {b.pvalue:.4f}")

# 2. Tienda piloto: antes y después de la lista de verificación
err = np.array([34, 15])
tot = np.array([400, 380])
z, pz = proportions_ztest(err, tot)
_, pf = stats.fisher_exact([[34, 400 - 34], [15, 380 - 15]])
print(f"(2) antes {34 / 400:.1%}, después {15 / 380:.1%}; "
      f"z = {z:.2f}, p = {pz:.4f}; exacta: p = {pf:.4f}")

# 3. ¿La proporción de pedidos con error depende de la sucursal?
suc = ["Norte", "Centro", "Sur", "Este"]
obs = np.array([[18, 282], [41, 259], [22, 278], [19, 281]])
chi2, p, gl, esp = stats.chi2_contingency(obs)
print(f"(3) χ² = {chi2:.2f}, gl = {gl}, p = {p:.5f}; "
      f"esperado mínimo = {esp.min():.1f}")
res = (obs - esp) / np.sqrt(esp)               # residuos de Pearson
for s, o, r in zip(suc, obs[:, 0], res[:, 0]):
    print(f"    {s:<7} con error: {o:>3} ({o / 300:.1%}), "
          f"residuo = {r:+.2f}")

# 4. Bondad de ajuste: ¿las quejas se reparten igual entre los días?
dias = ["lun", "mar", "mié", "jue", "vie", "sáb", "dom"]
quejas = np.array([21, 18, 20, 24, 31, 42, 39])
gf = stats.chisquare(quejas)
print(f"(4) χ² = {gf.statistic:.2f}, gl = 6, p = {gf.pvalue:.5f}")

# 5. Gráfico: observado y esperado (pedidos con error por sucursal)
# y quejas por día frente a la distribución uniforme
fig, ax = plt.subplots(1, 2, figsize=(7, 2.6))
xs = np.arange(4)
ax[0].bar(xs - 0.18, obs[:, 0], 0.36, color="0.35", label="observado")
ax[0].bar(xs + 0.18, esp[:, 0], 0.36, color="0.8", edgecolor="black",
          lw=0.5, label="esperado")
ax[0].set_xticks(xs, suc)
ax[0].set_ylabel("pedidos con error", fontsize=7)
ax[0].set_title("(a) Sucursal × error", fontsize=7.5)
ax[0].legend(fontsize=6.5, frameon=False)
ax[1].bar(dias, quejas, color="0.6", edgecolor="black", lw=0.5)
ax[1].axhline(quejas.mean(), color="black", ls="--", lw=0.8)
ax[1].text(-0.4, quejas.mean() + 1, "esperado si fueran iguales",
           fontsize=6.5)
ax[1].set_ylabel("quejas", fontsize=7)
ax[1].set_title("(b) Quejas por día de la semana", fontsize=7.5)
for a in ax:
    a.tick_params(labelsize=6.5)
    a.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap25_proporciones_chi2.png", dpi=300)
