"""Capítulo 34. Figuras conceptuales 34.1 y 34.2: la jerarquía de los
controles y los tres tipos de inspección según dónde actúan en la
cadena error, defecto y cliente."""
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

# Figura 34.1. Jerarquía de controles: del más fuerte al más débil
niveles = [("Eliminar la posibilidad del error por diseño",
            "el conector solo entra en una posición", 1.00),
           ("Prevenir: poka-yoke de control (detiene)",
            "la prensa no baja si falta la pieza", 0.93),
           ("Detectar en la fuente y detener: jidoka, andon",
            "la línea se para ante una anomalía", 0.86),
           ("Detectar después: inspección o prueba",
            "prueba eléctrica al final de la línea", 0.79),
           ("Advertir: alarmas y controles visuales",
            "luz o marca que avisa, pero no impide", 0.72),
           ("Depender de la persona: capacitación y procedimiento",
            "instrucción escrita y supervisión", 0.66)]
fig, ax = plt.subplots(figsize=(7, 3.0))
for i, (t, ej, w) in enumerate(niveles):
    y = len(niveles) - 1 - i
    gris = str(0.25 + 0.12 * i)
    ax.barh(y, w, color=gris, height=0.8, ec="black", lw=0.5)
    ax.text(0.01, y + 0.13, t, va="center", fontsize=6.8,
            color="white" if i < 3 else "black", weight="bold")
    ax.text(0.01, y - 0.2, ej, va="center", fontsize=6.3,
            color="white" if i < 3 else "black", style="italic")
ax.annotate("", (1.08, 5.3), (1.08, -0.3),
            arrowprops=dict(arrowstyle="->", lw=1))
ax.text(1.11, 2.5, "más eficaz\ny más\nconfiable", fontsize=6.5,
        va="center")
ax.set_xlim(0, 1.3)
ax.axis("off")
fig.tight_layout()
fig.savefig("fig34_01_jerarquia.png", dpi=300)

# Figura 34.2. Tipos de inspección en la cadena del defecto
fig, ax = plt.subplots(figsize=(7, 2.4))
ax.set_xlim(0, 14)
ax.set_ylim(0, 4.2)
ax.axis("off")
etapas = [(0.3, "Condición\nque causa\nel error"),
          (3.8, "Error\n(acción\nincorrecta)"),
          (7.3, "Defecto\nen el\nproducto"),
          (10.8, "Defecto\nen el\ncliente")]
for x, t in etapas:
    ax.add_patch(FancyBboxPatch((x, 2.3), 2.6, 1.5, fc="white",
                                ec="black", boxstyle="round,pad=0.05"))
    ax.text(x + 1.3, 3.05, t, ha="center", va="center", fontsize=6.8)
for x in (2.95, 6.45, 9.95):
    ax.annotate("", (x + 0.8, 3.05), (x, 3.05),
                arrowprops=dict(arrowstyle="->", lw=0.9))
insp = [(1.6, 5.1, "inspección en la fuente:\nactúa antes del error",
         "0.2"),
        (5.1, 8.6, "inspección informativa:\nsucesiva o autoinspección",
         "0.5"),
        (8.6, 12.1, "inspección por juicio:\nseparar lo bueno de lo malo",
         "0.75")]
for x0, x1, t, c in insp:
    ax.add_patch(FancyBboxPatch((x0, 0.25), x1 - x0 - 0.15, 1.5, fc=c,
                                ec="black", boxstyle="round,pad=0.03"))
    ax.text((x0 + x1) / 2 - 0.07, 1.0, t, ha="center", va="center",
            fontsize=6.4, color="white" if c != "0.75" else "black")
fig.tight_layout()
fig.savefig("fig34_02_inspeccion.png", dpi=300)
