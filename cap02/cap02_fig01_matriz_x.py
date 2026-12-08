"""Capítulo 2, figura 2.1: estructura de la matriz X de Hoshin Kanri.
Escala de grises para impresión en blanco y negro."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle

os.makedirs("figuras", exist_ok=True)
fig, ax = plt.subplots(figsize=(6.4, 5.4))
c, r, g = 0.0, 2.0, 1.4      # centro, semilado del cuadro central, ancho de las grillas
# Cuadro central dividido por la X
tri = {"S": [(-r, -r), (r, -r), (0, 0)], "N": [(-r, r), (r, r), (0, 0)],
       "O": [(-r, -r), (-r, r), (0, 0)], "E": [(r, -r), (r, r), (0, 0)]}
tonos = {"S": "#e3e3e3", "N": "#e3e3e3", "O": "#cfcfcf", "E": "#cfcfcf"}
for k, pts in tri.items():
    ax.add_patch(Polygon(pts, closed=True, facecolor=tonos[k], edgecolor="black", lw=1))
txt = {"S": (0, -1.25, 0, "1. Objetivos de avance\n(3 a 5 años)"),
       "O": (-1.25, 0, 90, "2. Objetivos anuales"),
       "N": (0, 1.25, 0, "3. Prioridades de mejora\n(proyectos)"),
       "E": (1.25, 0, -90, "4. Metas e indicadores")}
for x, y, rot, t in txt.values():
    ax.text(x, y, t, ha="center", va="center", rotation=rot, fontsize=8.5, fontweight="bold")
# Grillas de correlación en las cuatro esquinas
for (x0, y0) in [(-r - g, -r - g), (r, -r - g), (-r - g, r), (r, r)]:
    ax.add_patch(Rectangle((x0, y0), g, g, facecolor="white", edgecolor="black", lw=1))
    for i in range(1, 5):
        ax.plot([x0 + i * g / 5] * 2, [y0, y0 + g], color="#9a9a9a", lw=0.5)
        ax.plot([x0, x0 + g], [y0 + i * g / 5] * 2, color="#9a9a9a", lw=0.5)
# Marcas dentro de las celdas: 1 = relación fuerte (●), 2 = débil (○)
patrones = [
    [[1, 0, 0, 2, 0], [0, 1, 2, 0, 0], [2, 0, 1, 0, 0], [0, 0, 0, 1, 2], [0, 2, 0, 0, 1]],
    [[0, 1, 0, 0, 2], [1, 0, 0, 2, 0], [0, 0, 1, 0, 0], [2, 0, 0, 1, 0], [0, 0, 2, 0, 1]],
    [[1, 2, 0, 0, 0], [0, 1, 0, 2, 0], [0, 0, 1, 0, 2], [2, 0, 0, 1, 0], [0, 0, 2, 0, 1]],
    [[0, 0, 1, 0, 2], [1, 0, 0, 0, 0], [0, 2, 0, 1, 0], [0, 1, 0, 0, 2], [2, 0, 0, 1, 0]],
]
def marcar(x0, y0, patron, ancho, alto):
    filas, cols = len(patron), len(patron[0])
    for i, fila in enumerate(patron):
        for j, v in enumerate(fila):
            if v:
                cx = x0 + (j + 0.5) * ancho / cols
                cy = y0 + alto - (i + 0.5) * alto / filas
                ax.plot(cx, cy, "o", ms=4.5, mec="black", mew=0.8,
                        mfc="black" if v == 1 else "white", zorder=5)
esquinas = [(-r - g, -r - g), (r, -r - g), (-r - g, r), (r, r)]
for (x0, y0), patron in zip(esquinas, patrones):
    marcar(x0, y0, patron, g, g)
# Franjas donde se escriben las listas (filas abajo/arriba, columnas a los lados)
for k in range(1, 5):
    y = -r - k * g / 5
    ax.plot([-r, r], [y, y], color="#9a9a9a", lw=0.5)                # filas sur
    ax.plot([-r, r], [r + k * g / 5] * 2, color="#9a9a9a", lw=0.5)   # filas norte
    ax.plot([-r - k * g / 5] * 2, [-r, r], color="#9a9a9a", lw=0.5)  # columnas oeste
    ax.plot([r + k * g / 5] * 2, [-r, r], color="#9a9a9a", lw=0.5)   # columnas este
for (x0, y0, w, h) in [(-r, -r - g, 2 * r, g), (-r, r, 2 * r, g),
                       (-r - g, -r, g, 2 * r), (r, -r, g, 2 * r)]:
    ax.add_patch(Rectangle((x0, y0), w, h, fill=False, edgecolor="black", lw=1))
# Grilla de responsables y recursos: cruza las prioridades (filas norte)
ax.add_patch(Rectangle((r + g, r), 1.3, g, facecolor="#f2f2f2", edgecolor="black", lw=1))
for i in range(1, 4):
    ax.plot([r + g + i * 1.3 / 4] * 2, [r, r + g], color="#9a9a9a", lw=0.5)
for k in range(1, 5):
    ax.plot([r + g, r + g + 1.3], [r + k * g / 5] * 2, color="#9a9a9a", lw=0.5)
marcar(r + g, r, [[1, 2, 0, 0], [0, 1, 0, 2], [2, 0, 1, 0], [0, 0, 2, 1], [1, 0, 0, 2]], 1.3, g)
ax.text(r + g + 0.75, r - 0.2, "5. Responsables\ny recursos\n● líder  ○ apoyo", ha="center", va="top",
        fontsize=8, fontweight="bold")
ax.annotate("Grillas de correlación:\n● relación fuerte   ○ relación débil",
            xy=(r + g / 2, r + g), xytext=(r - 0.2, r + g + 0.55), fontsize=7.5,
            arrowprops=dict(arrowstyle="->", lw=0.8))
ax.set_xlim(-r - g - 0.2, r + g + 1.8); ax.set_ylim(-r - g - 0.2, r + g + 1.1)
ax.set_aspect("equal"); ax.axis("off")
fig.tight_layout()
fig.savefig("figuras/fig2_1_matriz_x.png", dpi=300, bbox_inches="tight", pad_inches=0.05)
print("listo")
