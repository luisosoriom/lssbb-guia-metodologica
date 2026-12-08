"""Capítulo 26. Figuras conceptuales 26.1 y 26.2: el embudo de causas de
la fase de analizar y una cadena de cinco porqués."""
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

# Figura 26.1. Embudo: de muchas causas posibles a la causa raíz
fig, ax = plt.subplots(figsize=(7, 3.0))
niveles = [("Causas posibles", "lluvia de ideas, Ishikawa, mapa del "
            "proceso", "30-60"),
           ("Causas probables", "matriz X-Y, AMEF, Pareto, "
            "estratificación", "8-15"),
           ("Causas verificadas", "datos: gráficos, pruebas de hipótesis, "
            "regresión", "2-4"),
           ("Causa raíz", "cinco porqués, árbol de fallas, "
            "prueba de encendido y apagado", "1-2")]
for i, (t, h, n) in enumerate(niveles):
    a1, a2 = 3.2 - 0.7 * i, 3.2 - 0.7 * (i + 1)
    y1, y2 = 4 - i, 3 - i
    ax.add_patch(Polygon([(5 - a1, y1), (5 + a1, y1), (5 + a2, y2),
                          (5 - a2, y2)], closed=True,
                         fc=str(0.92 - 0.17 * i), ec="black", lw=0.7))
    ax.text(5, y1 - 0.5, t, ha="center", va="center", fontsize=7,
            fontweight="bold", color="black" if i < 2 else "white")
    ax.text(8.7, y1 - 0.5, h, va="center", fontsize=6.3)
    ax.text(1.0, y1 - 0.5, n, va="center", ha="right", fontsize=6.3)
ax.text(1.0, 4.25, "cantidad típica", ha="right", fontsize=6.3,
        style="italic")
ax.text(8.7, 4.25, "herramientas", fontsize=6.3, style="italic")
ax.set_xlim(-0.5, 15.5)
ax.set_ylim(-0.1, 4.5)
ax.axis("off")
fig.tight_layout()
fig.savefig("fig26_01_embudo.png", dpi=300)

# Figura 26.2. Cinco porqués del caso
pasos = ["Problema: 212 tarjetas con soldadura abierta en el "
         "conector J4",
         "¿Por qué? Las patas del conector no tocan la pasta en el "
         "reflujo",
         "¿Por qué? La tarjeta se curva en el horno",
         "¿Por qué? Es de 1.0 mm y viaja sin soporte en el centro",
         "¿Por qué? El soporte se quitó al cambiar de modelo y no se "
         "repuso",
         "¿Por qué? La hoja de preparación del horno no incluye el "
         "soporte"]
fig, ax = plt.subplots(figsize=(7, 3.2))
for i, t in enumerate(pasos):
    yy = 5.5 - i
    ax.text(0.4 + 0.35 * i, yy, t, va="center", fontsize=6.6,
            bbox=dict(boxstyle="round,pad=0.35",
                      fc="0.85" if i == 0 else "0.3" if i == 5
                      else "white", ec="black", lw=0.6),
            color="white" if i == 5 else "black")
    if i < 5:
        ax.annotate("", (0.55 + 0.35 * (i + 1), yy - 0.72),
                    (0.55 + 0.35 * i, yy - 0.28),
                    arrowprops=dict(arrowstyle="-|>", lw=0.7,
                                    color="black"))
ax.text(8.6, 0.5, "causa raíz: falta un control\nen el método estándar",
        fontsize=6.6, ha="right", va="center", style="italic")
ax.set_xlim(0, 9)
ax.set_ylim(0, 6)
ax.axis("off")
fig.tight_layout()
fig.savefig("fig26_02_cinco_porques.png", dpi=300)
