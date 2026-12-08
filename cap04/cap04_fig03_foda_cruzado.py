"""Capítulo 4, figura 4.3. FODA cruzado (TOWS) de un operador logístico:
cada estrategia termina en un proyecto candidato para el portafolio."""
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

F = "F1 Experiencia con minoristas\nF2 Personal estable, baja rotación"
D = ("D1 Errores de picking: 1.2 %\n(referente: 0.3 %)\n"
     "D2 Sistema de almacén obsoleto")
O = ("O1 Auge del comercio\nelectrónico\nO2 Picking por\n"
     "radiofrecuencia accesible")
A = ("A1 Cliente principal con\nalto poder y ofertas de\nla competencia\n"
     "A2 Jornada laboral más corta")
celdas = {
    "FO": ("F1 + O1: ofrecer un servicio\nde comercio electrónico",
           "Proyecto DFSS:\nnuevo servicio"),
    "DO": ("D1 + D2 + O2: picking por\nradiofrecuencia con trazabilidad",
           "Proyecto DMAIC:\nerrores de picking"),
    "FA": ("F2 + A1: estandarizar el\nservicio al cliente principal",
           "Proyecto Lean:\ntrabajo estándar"),
    "DA": ("D2 + A2: menos tiempo perdido\nen búsquedas y reprocesos",
           "Proyecto Lean:\nproductividad"),
}
fig, ax = plt.subplots(figsize=(7, 4.6))
ax.set_xlim(0, 3)
ax.set_ylim(0, 3)
ax.axis("off")

def caja(x, y, gris, titulo, texto, proyecto=None):
    ax.add_patch(Rectangle((x, y), 1, 1, facecolor=gris,
                           edgecolor="black", lw=0.8))
    ax.text(x + 0.05, y + 0.93, titulo, fontsize=8, fontweight="bold",
            va="top")
    ax.text(x + 0.05, y + 0.76, texto, fontsize=7, va="top")
    if proyecto:  # recuadro con el proyecto candidato
        ax.text(x + 0.5, y + 0.16, proyecto, fontsize=7, ha="center",
                va="center", fontweight="bold",
                bbox=dict(boxstyle="round", fc="white", ec="black",
                          lw=0.8))

caja(1, 2, "0.85", "Fortalezas (F)", F)
caja(2, 2, "0.85", "Debilidades (D)", D)
caja(0, 1, "0.85", "Oportunidades (O)", O)
caja(0, 0, "0.85", "Amenazas (A)", A)
ax.text(0.5, 2.5, "FODA\ncruzado", ha="center", va="center",
        fontsize=9, fontweight="bold")
for clave, (x, y) in {"FO": (1, 1), "DO": (2, 1), "FA": (1, 0),
                      "DA": (2, 0)}.items():
    estrategia, proyecto = celdas[clave]
    caja(x, y, "white", f"Estrategia {clave}", estrategia, proyecto)
fig.tight_layout()
fig.savefig("cap04_foda_cruzado.png", dpi=300, bbox_inches="tight")
