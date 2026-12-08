"""Capítulo 25. Kruskal-Wallis y prueba de la mediana para una respuesta
ordinal: satisfacción (escala de 1 a 5) de los clientes de tres canales
de pedido, con comparaciones por pares ajustadas. Caso: restaurantes."""
import numpy as np
import matplotlib.pyplot as plt
from itertools import combinations
from scipy import stats

rng = np.random.default_rng(5)
canales = {"app propia": [0.04, 0.08, 0.20, 0.38, 0.30],
           "app de terceros": [0.12, 0.18, 0.28, 0.27, 0.15],
           "teléfono": [0.06, 0.10, 0.22, 0.36, 0.26]}
datos = {c: rng.choice([1, 2, 3, 4, 5], 60, p=p)
         for c, p in canales.items()}

# 1. Kruskal-Wallis y prueba de la mediana de Mood
h = stats.kruskal(*datos.values())
md = stats.median_test(*datos.values())
for c, x in datos.items():
    print(f"{c:<16} mediana = {np.median(x):.0f}, "
          f"% satisfechos (4-5) = {np.mean(x >= 4):.0%}")
print(f"Kruskal-Wallis: H = {h.statistic:.2f}, p = {h.pvalue:.4f}")
print(f"Prueba de la mediana: χ² = {md.statistic:.2f}, p = {md.pvalue:.4f}")

# 2. Pares con Mann-Whitney y ajuste de Bonferroni (3 comparaciones)
for a, b in combinations(datos, 2):
    p = stats.mannwhitneyu(datos[a], datos[b]).pvalue
    print(f"  {a} vs {b}: p ajustado = {min(1, 3 * p):.4f}")

# 3. Gráfico: distribución de las respuestas por canal (barras apiladas)
fig, ax = plt.subplots(figsize=(7, 2.4))
grises = ["0.15", "0.4", "0.6", "0.8", "0.95"]
for i, (c, x) in enumerate(datos.items()):
    izq = 0
    for v in range(1, 6):
        f = np.mean(x == v)
        ax.barh(i, f, left=izq, color=grises[v - 1], edgecolor="black",
                lw=0.4, label=str(v) if i == 0 else None)
        izq += f
ax.set_yticks(range(3), list(datos))
ax.invert_yaxis()
ax.set_xlabel("proporción de respuestas", fontsize=7)
ax.legend(title="satisfacción", fontsize=6.5, title_fontsize=6.5,
          ncol=5, frameon=False, loc="lower center",
          bbox_to_anchor=(0.5, 1.0))
ax.tick_params(labelsize=6.5)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap25_kruskal.png", dpi=300)
