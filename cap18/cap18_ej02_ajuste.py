"""Capítulo 18. Ajuste de distribuciones a tiempos de reparación de fugas:
normal, lognormal y Weibull, comparadas con el criterio de información de
Akaike (AIC) y con la probabilidad de superar 12 horas que predice cada una.
Caso: empresa de acueducto."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

rng = np.random.default_rng(18)
horas = rng.lognormal(mean=np.log(3), sigma=0.6, size=120).round(2)

modelos = {"Normal": stats.norm, "Lognormal": stats.lognorm,
           "Weibull": stats.weibull_min}
filas, ajustes = [], {}
for nombre, dist in modelos.items():
    par = dist.fit(horas) if nombre == "Normal" else dist.fit(horas, floc=0)
    ll = dist.logpdf(horas, *par).sum()
    k = len(par) - (0 if nombre == "Normal" else 1)   # loc fijo en cero
    ajustes[nombre] = (dist, par)
    filas.append((nombre, 2 * k - 2 * ll, dist.sf(12, *par),
                  dist.cdf(0, *par)))
tabla = pd.DataFrame(filas, columns=["modelo", "AIC", "P(> 12 h)",
                                     "P(< 0 h)"])
tabla = tabla.set_index("modelo").sort_values("AIC")
print(f"Observado: media = {horas.mean():.2f} h, mediana = "
      f"{np.median(horas):.2f} h, P(> 12 h) = {(horas > 12).mean():.3f}")
print(tabla.round(4).to_string())

# Gráfico: histograma con las tres densidades ajustadas
fig, ax = plt.subplots(figsize=(7, 3.4))
ax.hist(horas, bins=24, density=True, color="0.88", edgecolor="black",
        lw=0.5)
x = np.linspace(0.01, horas.max() * 1.1, 400)
for (nombre, (dist, par)), ls in zip(ajustes.items(), [":", "-", "--"]):
    ax.plot(x, dist.pdf(x, *par), color="black", ls=ls, lw=1.2,
            label=f"{nombre} (AIC = {tabla.loc[nombre, 'AIC']:.0f})")
ax.axvline(12, color="black", lw=0.8)
ax.text(12.2, ax.get_ylim()[1] * .5, "12 horas", fontsize=7)
ax.set_xlabel("Horas de reparación", fontsize=8)
ax.set_yticks([])
ax.legend(fontsize=7, frameon=False)
ax.tick_params(labelsize=7)
ax.spines[["top", "right", "left"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap18_ajuste.png", dpi=300)
