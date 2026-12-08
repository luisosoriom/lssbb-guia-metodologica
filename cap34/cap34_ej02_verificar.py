"""Capítulo 34. Verificar que el poka-yoke funciona: tasa de errores de
cruce detectados por la prueba eléctrica, antes y después de la guía
luminosa de cavidades; prueba exacta de tasas y carta U por etapas."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

rng = np.random.default_rng(34)
sem = 16
arneses = rng.integers(7200, 7900, sem)           # producción semanal
tasa = np.where(np.arange(sem) < 8, 30e-4, 4e-4)  # errores por arnés
errores = rng.poisson(tasa * arneses)
etapa = np.where(np.arange(sem) < 8, "antes", "después")
pd.DataFrame({"semana": range(1, sem + 1), "arneses": arneses,
              "errores": errores, "etapa": etapa}).to_csv(
    "cap34_errores.csv", index=False)

a, d = etapa == "antes", etapa == "después"
ea, ed = errores[a].sum(), errores[d].sum()
na, nd = arneses[a].sum(), arneses[d].sum()
print(f"Antes:   {ea} errores en {na} arneses = "
      f"{ea / na * 1e4:.1f} por 10 000")
print(f"Después: {ed} errores en {nd} arneses = "
      f"{ed / nd * 1e4:.1f} por 10 000")
# Prueba exacta: con el total fijo, los errores de "después" siguen una
# binomial con p = nd / (na + nd) si las tasas fueran iguales
r = stats.binomtest(int(ed), int(ea + ed), nd / (na + nd),
                    alternative="less")
print(f"Prueba exacta de tasas: valor p = {r.pvalue:.1e}")
print(f"Razón de tasas = {(ed / nd) / (ea / na):.2f}")

fig, ax = plt.subplots(figsize=(7, 2.8))
u = errores / arneses * 1e4
k = np.arange(1, sem + 1)
for m in (a, d):
    ub = errores[m].sum() / arneses[m].sum() * 1e4
    s = 3 * np.sqrt(ub / (arneses[m] / 1e4))
    ax.step(k[m], ub + s, where="mid", color="0.3", ls="--", lw=0.8)
    ax.step(k[m], np.maximum(0, ub - s), where="mid", color="0.3",
            ls="--", lw=0.8)
    ax.hlines(ub, k[m][0] - 0.5, k[m][-1] + 0.5, color="0.3", lw=0.8)
ax.plot(k, u, "o-", color="black", ms=3.5, lw=0.7, mfc="white")
ax.axvline(8.5, color="black", lw=0.8)
ax.text(4.5, 55, "antes", ha="center", fontsize=7)
ax.text(12.5, 55, "con guía luminosa", ha="center", fontsize=7)
ax.set_ylim(0, 58)
ax.set_xlabel("semana", fontsize=7)
ax.set_ylabel("errores por 10 000 arneses", fontsize=7)
ax.tick_params(labelsize=6.5)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap34_verificar.png", dpi=300)
