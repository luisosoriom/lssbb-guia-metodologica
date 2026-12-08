"""Capítulo 27. Figuras conceptuales 27.1 y 27.2: divergir y converger
al generar y seleccionar soluciones, y el diagrama de estrella
(starburst) de preguntas sobre una solución."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

# Figura 27.1. Divergir para generar, converger para seleccionar
fig, ax = plt.subplots(figsize=(7, 2.6))
ax.add_patch(Polygon([(-0.4, 2), (4, 3.8), (8.4, 2), (4, 0.2)],
                     closed=True, fc="0.92", ec="black", lw=0.8))
ax.plot([4, 4], [0.2, 3.8], color="black", lw=0.6, ls="--")
ax.text(-0.6, 2, "causas raíz\nverificadas", ha="right", va="center",
        fontsize=6.8)
ax.text(8.6, 2, "solución\nseleccionada", ha="left", va="center",
        fontsize=6.8)
ax.text(2.3, 2.25, "DIVERGIR", ha="center", fontsize=7.5,
        fontweight="bold")
ax.text(2.3, 1.55, "lluvia de ideas,\nbrainwriting, SCAMPER,\n"
        "seis sombreros,\njuego de roles", ha="center",
        va="center", fontsize=6.2)
ax.text(5.7, 2.25, "CONVERGER", ha="center", fontsize=7.5,
        fontweight="bold")
ax.text(5.7, 1.55, "criterios, Pugh,\nmatriz ponderada,\n"
        "AHP, esfuerzo-impacto,\nestrella", ha="center", va="center",
        fontsize=6.2)
ax.text(4, 3.95, "no criticar", ha="right", fontsize=6.2,
        style="italic")
ax.text(4.1, 3.95, "evaluar con criterios", ha="left", fontsize=6.2,
        style="italic")
ax.set_xlim(-2.4, 10.4)
ax.set_ylim(0, 4.3)
ax.axis("off")
fig.tight_layout()
fig.savefig("fig27_01_divergir_converger.png", dpi=300)

# Figura 27.2. Estrella de preguntas (starburst)
fig, ax = plt.subplots(figsize=(7, 3.4))
r_ext, r_int = 1.0, 0.45
pts = []
for i in range(12):
    a = np.deg2rad(90 - i * 30)
    r = r_ext if i % 2 == 0 else r_int
    pts.append((r * np.cos(a), r * np.sin(a)))
ax.add_patch(Polygon(pts, closed=True, fc="0.9", ec="black", lw=0.8))
ax.text(0, 0, "Inspección\nde salida\n(S2)", ha="center", va="center",
        fontsize=6.8, fontweight="bold")
preg = [("¿Quién?", "¿quién inspecciona?, ¿quién\nrecibe el reporte?"),
        ("¿Qué?", "¿qué puntos revisa?, ¿qué\npasa si un bus no pasa?"),
        ("¿Cuándo?", "¿antes de cada salida?, ¿cuánto\ntiempo toma?"),
        ("¿Dónde?", "¿en el patio o en la fosa?,\n¿con qué luz?"),
        ("¿Por qué?", "¿por qué el conductor y no\nel mecánico?"),
        ("¿Cómo?", "¿con lista en papel o en el\nteléfono?, "
                   "¿cómo se audita?")]
pos = [(0, 1.62, "center"), (1.1, 0.62, "left"), (1.1, -0.38, "left"),
       (0, -1.12, "center"), (-1.1, -0.38, "right"),
       (-1.1, 0.62, "right")]
for (x, yy, ha), (q, t) in zip(pos, preg):
    ax.text(x, yy, q, ha=ha, va="bottom", fontsize=7, fontweight="bold")
    ax.text(x, yy - 0.04, t, ha=ha, va="top", fontsize=6)
ax.set_xlim(-3.2, 3.2)
ax.set_ylim(-1.65, 1.95)
ax.set_aspect("equal")
ax.axis("off")
fig.tight_layout()
fig.savefig("fig27_02_estrella.png", dpi=300)
