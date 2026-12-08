"""Capítulo 4, figura 4.2. Cinco fuerzas de Porter para un operador
logístico. La intensidad de cada fuerza se marca con 1 a 3 cuadros
llenos dentro de su recuadro."""
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle

fuerzas = {  # nombre: (x, y, intensidad 1-3, motivo)
    "Rivalidad entre\noperadores":
        (0.5, 0.5, 3, "muchos operadores;\nguerra de tarifas"),
    "Amenaza de\nnuevos entrantes":
        (0.5, 0.86, 2, "exige bodegas y\ntecnología"),
    "Poder de negociación\nde los proveedores":
        (0.13, 0.5, 1, "transportistas\nfragmentados"),
    "Poder de negociación\nde los clientes":
        (0.87, 0.5, 3, "un cliente aporta\n50 % de ingresos"),
    "Amenaza de\nsustitutos":
        (0.5, 0.14, 2, "clientes que operan\nsu propia bodega"),
}
fig, ax = plt.subplots(figsize=(7, 4.4))
ax.set_xlim(-0.06, 1.06)
ax.set_ylim(0, 1)
ax.axis("off")
w, h = 0.25, 0.25
for nombre, (x, y, nivel, motivo) in fuerzas.items():
    centro = nombre.startswith("Rivalidad")
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                                boxstyle="round,pad=0.01", lw=1.6 if centro
                                else 0.8, facecolor="white",
                                edgecolor="black"))
    ax.text(x, y + 0.07, nombre, ha="center", va="center", fontsize=7.5,
            fontweight="bold")
    ax.text(x, y - 0.025, motivo, ha="center", va="center", fontsize=7)
    for k in range(3):  # tres cuadros: llenos según la intensidad
        ax.add_patch(Rectangle((x - 0.045 + k * 0.032, y - 0.105), 0.026,
                               0.026, edgecolor="black", lw=0.6,
                               facecolor="black" if k < nivel
                               else "white"))
# Flechas desde cada fuerza hacia la rivalidad central
flechas = [(0.5, 0.735, 0.5, 0.635), (0.5, 0.265, 0.5, 0.365),
           (0.26, 0.5, 0.365, 0.5), (0.74, 0.5, 0.635, 0.5)]
for x1, y1, x2, y2 in flechas:
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="->", lw=1))
ax.text(1.04, 0.02, "Intensidad: ■□□ baja  ■■□ media  ■■■ alta",
        ha="right", fontsize=7.5)
fig.tight_layout()
fig.savefig("cap04_cinco_fuerzas.png", dpi=300, bbox_inches="tight")
