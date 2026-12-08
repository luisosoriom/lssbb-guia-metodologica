"""Capítulo 27. Pesos de los criterios con comparaciones por pares (AHP,
proceso analítico jerárquico) y matriz de selección ponderada de las
soluciones finalistas. Caso: transporte urbano de buses."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

crit = ["disponibilidad", "costo", "tiempo", "aceptación", "sostener"]
# A[i, j]: cuánto más importante es el criterio i que el j (escala 1-9)
A = np.array([[1,   3,   5,   5,   3],
              [1/3, 1,   3,   3,   1],
              [1/5, 1/3, 1,   1,   1/3],
              [1/5, 1/3, 1,   1,   1/3],
              [1/3, 1,   3,   3,   1]])
val, vec = np.linalg.eig(A)
k = np.argmax(val.real)
w = np.abs(vec[:, k].real)
w = w / w.sum()                                # pesos de los criterios
lmax, n = val[k].real, len(crit)
ic = (lmax - n) / (n - 1)                      # índice de consistencia
rc = ic / 1.12                                 # índice aleatorio, n = 5
for c, p in zip(crit, w):
    print(f"peso de {c:<15}{p:.3f}")
print(f"λ máx = {lmax:.3f}; IC = {ic:.3f}; RC = {rc:.3f} "
      f"({'aceptable' if rc < 0.10 else 'revisar juicios'})")

# Calificación de 1 a 9 de cada solución en cada criterio
cal = pd.DataFrame({"S1 preventivo": [8, 4, 5, 7, 7],
                    "S2 inspección": [6, 9, 9, 6, 8],
                    "S3 kanban": [6, 7, 8, 7, 8],
                    "S1+S2+S3": [9, 5, 5, 7, 7]}, index=crit)
aporte = cal.mul(w, axis=0)
total = aporte.sum().sort_values(ascending=False)
print(total.round(2).to_string())

# Gráfico: puntaje ponderado apilado por criterio
fig, ax = plt.subplots(figsize=(7, 2.7))
grises = ["0.15", "0.4", "0.6", "0.8", "0.95"]
izq = np.zeros(len(total))
for c, g in zip(crit, grises):
    v = aporte.loc[c, total.index].values
    ax.barh(range(len(total)), v, left=izq, color=g, edgecolor="black",
            lw=0.4, label=f"{c} ({w[crit.index(c)]:.2f})")
    izq += v
for i, t in enumerate(total.values):
    ax.text(t + 0.08, i, f"{t:.2f}", va="center", fontsize=6.5)
ax.set_yticks(range(len(total)), total.index)
ax.invert_yaxis()
ax.set_xlim(0, 9.5)
ax.set_xlabel("puntaje ponderado (máximo 9)", fontsize=7)
ax.legend(fontsize=6, ncol=5, frameon=False, loc="lower center",
          bbox_to_anchor=(0.45, 1.0), title="criterio (peso)",
          title_fontsize=6)
ax.tick_params(labelsize=6.5)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap27_matriz_ponderada.png", dpi=300)
