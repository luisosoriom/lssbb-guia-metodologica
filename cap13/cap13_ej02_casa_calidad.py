"""Capítulo 13. Matriz de relaciones de la casa de la calidad (QFD):
importancia técnica de cada característica a partir del peso de los
requisitos del cliente y de relaciones 9-3-1. Caso: tienda en línea."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

requisitos = {"Entrega en la fecha prometida": 5,
              "Producto sin daños al llegar": 5,
              "Rastreo del pedido en tiempo real": 4,
              "Devolución gratuita en 30 días": 3,
              "Aviso con ventana de 2 horas": 3}
tecnicas = ["Tiempo de\npreparación (h)", "Exactitud de\ninventario (%)",
            "Pedidos con\nrastreo (%)", "Ventana\ncomprometida (h)",
            "Daños en\ntránsito (%)", "Proceso de\ndevolución (días)"]
relacion = np.array([[9, 3, 1, 3, 0, 0],      # 9 fuerte, 3 media, 1 débil
                     [1, 0, 0, 0, 9, 0],
                     [0, 0, 9, 3, 0, 0],
                     [0, 1, 0, 0, 3, 9],
                     [3, 0, 3, 9, 0, 0]])
pesos = np.array(list(requisitos.values()))
importancia = pesos @ relacion
relativa = importancia / importancia.sum()
tabla = pd.DataFrame({"importancia": importancia,
                      "relativa": relativa.round(3)},
                     index=[t.replace("\n", " ") for t in tecnicas])
print(tabla.sort_values("importancia", ascending=False).to_string())

# Gráfico: matriz con el símbolo de cada relación dentro de la celda
simbolo = {9: "●", 3: "○", 1: "△", 0: ""}
n_req, n_tec = relacion.shape
fig, ax = plt.subplots(figsize=(7, 4.6))
for i in range(n_req):
    for j in range(n_tec):
        ax.add_patch(plt.Rectangle((j, i), 1, 1, fill=False, lw=0.6))
        ax.text(j + 0.5, i + 0.5, simbolo[relacion[i, j]], ha="center",
                va="center", fontsize=13)
for j, (imp, rel) in enumerate(zip(importancia, relativa)):
    ax.add_patch(plt.Rectangle((j, n_req), 1, 1, lw=0.6,
                               facecolor="0.85" if rel == relativa.max()
                               else "white", edgecolor="black"))
    ax.text(j + 0.5, n_req + 0.5, f"{imp}\n{rel:.0%}", ha="center",
            va="center", fontsize=8)
for i, (req, peso) in enumerate(requisitos.items()):
    ax.text(-0.1, i + 0.5, f"{req}  [{peso}]", ha="right", va="center",
            fontsize=8)
ax.text(-0.1, n_req + 0.5, "Importancia técnica", ha="right",
        va="center", fontsize=8, fontweight="bold")
for j, t in enumerate(tecnicas):
    ax.text(j + 0.5, -0.1, t, ha="center", va="bottom", fontsize=7.5,
            rotation=90)
ax.text(n_tec, n_req + 1.45, "● 9 fuerte   ○ 3 media   △ 1 débil",
        ha="right", fontsize=8)
ax.set_xlim(-0.05, n_tec)
ax.set_ylim(n_req + 1.6, -2.1)
ax.set_aspect("equal")
ax.axis("off")
fig.tight_layout()
fig.savefig("cap13_casa_calidad.png", dpi=300, bbox_inches="tight")
