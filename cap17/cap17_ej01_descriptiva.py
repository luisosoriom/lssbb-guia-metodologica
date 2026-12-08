"""Capítulo 17. Estadística descriptiva y análisis gráfico: medidas de
tendencia central, dispersión y forma; histograma, diagrama de caja por
estrato, gráfico de corrida y gráfico de probabilidad normal con prueba de
Shapiro-Wilk. Caso: tiempo de rotación de aeronaves en plataforma."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

rng = np.random.default_rng(17)
dias, k = 20, 4                    # 20 días, 4 rotaciones por turno y día
filas = []
for d in range(dias):              # en orden cronológico: mañana y tarde
    filas += [(d + 1, "Mañana", m) for m in rng.normal(36, 3.5, k)]
    filas += [(d + 1, "Tarde", m) for m in rng.normal(49, 5, k)]
df = pd.DataFrame(filas, columns=["dia", "turno", "minutos"]).round(1)


def resumen(x):
    q1, q3 = np.percentile(x, [25, 75])
    return pd.Series({"n": len(x), "media": x.mean(), "mediana": x.median(),
                      "desv. est.": x.std(ddof=1), "rango": np.ptp(x),
                      "RIC": q3 - q1, "CV (%)": 100 * x.std() / x.mean(),
                      "asimetría": stats.skew(x),
                      "curtosis": stats.kurtosis(x),
                      "p Shapiro-Wilk": stats.shapiro(x).pvalue})


tabla = pd.concat({"Total": resumen(df.minutos),
                   **{t: resumen(g.minutos) for t, g in
                      df.groupby("turno")}}, axis=1)
print(tabla.round(2).to_string())

# Gráfico: cuatro vistas de los mismos datos
fig, ax = plt.subplots(2, 2, figsize=(7, 5.2))
a = ax[0, 0]
a.hist(df.minutos, bins=18, color="0.75", edgecolor="black", lw=0.6)
a.axvline(df.minutos.mean(), color="black", ls="--", lw=1)
a.axvline(40, color="black", lw=1.2)
a.text(39.7, a.get_ylim()[1] * .92, "meta 40", fontsize=7, ha="right")
a.set_title("(a) Histograma: dos jorobas", fontsize=8)
a = ax[0, 1]
grupos = [g.minutos for _, g in df.groupby("turno")]
a.boxplot(grupos, tick_labels=["Mañana", "Tarde"], widths=0.5,
          medianprops=dict(color="black", lw=1.5))
a.axhline(40, color="black", lw=1, ls=":")
a.set_title("(b) Caja por turno: el estrato explica", fontsize=8)
a = ax[1, 0]
a.plot(df.index + 1, df.minutos, color="black", lw=0.6, marker="o", ms=2)
a.axhline(df.minutos.median(), color="black", ls="--", lw=0.8)
a.set_title("(c) Gráfico de corrida: patrón que se repite", fontsize=8)
a.set_xlabel("Rotación", fontsize=7)
a = ax[1, 1]
(osm, osr), (pend, inter, _) = stats.probplot(df.minutos)
a.plot(osm, osr, "o", ms=2.5, color="black")
a.plot(osm, pend * osm + inter, color="black", lw=0.8)
a.set_title("(d) Probabilidad normal: curva en S", fontsize=8)
a.set_xlabel("Cuantil teórico normal", fontsize=7)
for a in ax.flat:
    a.tick_params(labelsize=7)
    a.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap17_descriptiva.png", dpi=300)
