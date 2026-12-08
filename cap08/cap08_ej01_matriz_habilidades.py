"""Capítulo 8. Matriz de habilidades: cobertura por tarea frente al mínimo
requerido y brechas de capacitación. Caso: limpieza de habitaciones en
un hotel urbano. Niveles: 0 sin formación, 1 en formación, 2 con
supervisión, 3 autónoma, 4 puede enseñar."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

tareas = ["Tendido de cama", "Limpieza de baño", "Reposición de amenidades",
          "Revisión final con lista", "Manejo de químicos",
          "Reporte a mantenimiento"]
niveles = pd.DataFrame(
    [[4, 3, 4, 2, 3, 1],
     [3, 3, 3, 1, 2, 2],
     [4, 4, 3, 3, 3, 1],
     [2, 2, 3, 1, 1, 0],
     [3, 3, 4, 2, 3, 1],
     [3, 2, 3, 1, 1, 1],
     [1, 1, 2, 0, 1, 0],
     [3, 3, 3, 2, 2, 1]],
    index=[f"A{i}" for i in range(1, 9)], columns=tareas)
MINIMO = 4                      # personas autónomas por tarea y turno

cobertura = (niveles >= 3).sum()
resumen = pd.DataFrame({"autonomas": cobertura,
                        "brecha": (MINIMO - cobertura).clip(lower=0),
                        "instructoras": (niveles == 4).sum()})
print(resumen.to_string())
print(f"\nTareas bajo el mínimo: {(resumen.brecha > 0).sum()} de "
      f"{len(tareas)}; personas a formar: {resumen.brecha.sum()}")

# Gráfico: matriz con el nivel dentro de cada celda y la cobertura
fig, ax = plt.subplots(figsize=(7, 4.2))
ax.imshow(niveles.T, cmap="Greys", vmin=0, vmax=6, aspect="auto")
for j in range(niveles.shape[1]):
    for i in range(niveles.shape[0]):
        v = niveles.iat[i, j]
        ax.text(i, j, v, ha="center", va="center", fontsize=8,
                color="white" if v >= 4 else "black")
    marca = "✔" if resumen.brecha.iloc[j] == 0 else "✖"
    ax.text(niveles.shape[0] - 0.3, j,
            f"{cobertura.iloc[j]}/{MINIMO} {marca}", va="center",
            fontsize=8, fontweight="bold")
ax.set_xticks(range(8), niveles.index)
ax.set_yticks(range(len(tareas)), tareas, fontsize=8)
ax.set_xticks(np.arange(-0.5, 8), minor=True)
ax.set_yticks(np.arange(-0.5, len(tareas)), minor=True)
ax.grid(which="minor", color="black", lw=0.6)
ax.tick_params(which="minor", length=0)
ax.set_xlabel("Integrantes del equipo (nivel 0 a 4)")
ax.text(7.7, -0.7, "Autónomas", fontsize=8)
for s in ax.spines.values():
    s.set_visible(False)
fig.tight_layout()
fig.savefig("cap08_matriz_habilidades.png", dpi=300, bbox_inches="tight")
