"""Capítulo 10, figura 10.1. Estructura de un informe A3, con el contenido
resumido del caso del taller de servicio automotriz."""
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

bloques = [  # (columna, fila superior, alto, título, texto)
    (0, 0, 1.0, "1. Antecedentes",
     "Clientes esperan su vehículo 1 día más de lo prometido;\n"
     "28 % de las órdenes se entregan tarde."),
    (0, 1.0, 1.3, "2. Situación actual",
     "Técnicos pierden 52 min por turno buscando\n"
     "herramientas y repuestos (muestreo de 2 semanas)."),
    (0, 2.3, 0.8, "3. Objetivo",
     "Entregas a tiempo ≥ 90 % en 12 semanas."),
    (0, 3.1, 1.4, "4. Análisis de causas",
     "Sin lugar fijo para herramientas; repuestos sin rotular;\n"
     "orden de trabajo sin secuencia estándar."),
    (1, 0, 1.6, "5. Contramedidas",
     "5S en bahías y bodega; tableros de sombras;\n"
     "kit de repuestos por orden; trabajo estándar\n"
     "del servicio de 10 000 km."),
    (1, 1.6, 1.5, "6. Plan de implementación",
     "Qué, quién y cuándo: 5S (sem. 1–4), kits (sem. 3–6),\n"
     "trabajo estándar (sem. 5–8), auditorías (desde sem. 4)."),
    (1, 3.1, 1.4, "7. Seguimiento",
     "Búsqueda: 52 → 9 min por turno.\n"
     "Entregas a tiempo: 72 % → 91 %.\n"
     "Auditoría 5S semanal."),
]
fig, ax = plt.subplots(figsize=(7, 4.6))
ax.set_xlim(0, 2)
ax.set_ylim(4.75, -0.35)
ax.axis("off")
ax.text(1, -0.2, "A3: Entregas tardías en el taller de servicio",
        ha="center", fontsize=10, fontweight="bold")
for col, y, alto, titulo, texto in bloques:
    ax.add_patch(Rectangle((col + 0.02, y + 0.03), 0.96, alto - 0.06,
                           facecolor="white", edgecolor="black", lw=0.8))
    ax.text(col + 0.05, y + 0.17, titulo, fontsize=8.5, fontweight="bold",
            va="center")
    ax.text(col + 0.05, y + 0.35, texto, fontsize=7.2, va="top")
ax.text(0.5, 4.65, "Planificar (P)", ha="center", fontsize=8,
        style="italic")
ax.text(1.5, 4.65, "Hacer, verificar y actuar (D, C, A)", ha="center",
        fontsize=8, style="italic")
fig.tight_layout()
fig.savefig("cap10_estructura_a3.png", dpi=300)
