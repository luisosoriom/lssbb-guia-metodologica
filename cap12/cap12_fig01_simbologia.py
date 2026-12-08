"""Capítulo 12. Figura: simbología básica de un mapa de flujo de valor
en oficinas y servicios, dibujada con formas simples."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle, Circle

fig, ax = plt.subplots(figsize=(7, 3.2))
k = dict(fc="white", ec="black", lw=0.8)


def celda(i):
    """Centro (x, y) de la celda i en una cuadrícula de 5 x 2."""
    return 1.4 * (i % 5) + 0.7, 2.6 - 1.6 * (i // 5)


x, y = celda(0)                                 # cliente o proveedor
ax.add_patch(Polygon([(x - .4, y - .25), (x - .4, y + .1), (x - .2, y + .25),
                      (x - .2, y + .1), (x, y + .25), (x, y + .1),
                      (x + .2, y + .25), (x + .2, y + .1), (x + .4, y + .25),
                      (x + .4, y - .25)], **k))
x, y = celda(1)                                 # bloque de proceso
ax.add_patch(Rectangle((x - .4, y - .3), .8, .6, **k))
ax.plot([x - .4, x + .4], [y - .15, y - .15], color="black", lw=0.6)
x, y = celda(2)                                 # caja de datos
ax.add_patch(Rectangle((x - .35, y - .3), .7, .6, **k))
for d in (-.1, .1):
    ax.plot([x - .35, x + .35], [y + d, y + d], color="black", lw=0.5)
x, y = celda(3)                                 # sistema de TI
ax.add_patch(Rectangle((x - .4, y - .15), .8, .3, fc="0.85", ec="black",
                       lw=0.8))
x, y = celda(4)                                 # inventario o cola
ax.add_patch(Polygon([(x - .25, y - .22), (x + .25, y - .22),
                      (x, y + .25)], **k))
ax.text(x, y - .08, "I", ha="center", fontsize=8, fontweight="bold")
x, y = celda(5)                                 # empujar (push)
ax.annotate("", xy=(x + .45, y), xytext=(x - .45, y),
            arrowprops=dict(arrowstyle="-|>", ls=(0, (3, 2)), lw=1.2,
                            color="black"))
x, y = celda(6)                                 # información manual
ax.annotate("", xy=(x + .45, y), xytext=(x - .45, y),
            arrowprops=dict(arrowstyle="-|>", lw=0.8, color="black"))
x, y = celda(7)                                 # información electrónica
ax.plot([x - .45, x - .05, x + .05, x + .4],
        [y + .05, y + .05, y - .05, y - .05], color="black", lw=0.8)
ax.annotate("", xy=(x + .45, y - .05), xytext=(x + .3, y - .05),
            arrowprops=dict(arrowstyle="-|>", lw=0.8, color="black"))
x, y = celda(8)                                 # explosión kaizen
ang = np.linspace(0, 2 * np.pi, 25)
r = np.where(np.arange(25) % 2 == 0, .32, .2)
ax.add_patch(Polygon(np.c_[x + r * np.cos(ang), y + .8 * r * np.sin(ang)],
                     fc="0.85", ec="black", lw=0.8))
x, y = celda(9)                                 # persona
ax.add_patch(Circle((x, y + .05), .15, **k))
ax.add_patch(Polygon([(x - .22, y - .3), (x + .22, y - .3),
                      (x + .12, y - .1), (x - .12, y - .1)], **k))
nombres = ["Cliente o proveedor", "Bloque de proceso", "Caja de datos",
           "Sistema de TI", "Inventario o cola", "Empujar (push)",
           "Información manual", "Información\nelectrónica",
           "Explosión kaizen", "Persona"]
for i, n in enumerate(nombres):
    x, y = celda(i)
    ax.text(x, y - .45, n, ha="center", va="top", fontsize=7)
ax.set_xlim(0, 7)
ax.set_ylim(0.3, 3.1)
ax.set_aspect("equal")
ax.axis("off")
fig.tight_layout()
fig.savefig("cap12_simbologia.png", dpi=300)
