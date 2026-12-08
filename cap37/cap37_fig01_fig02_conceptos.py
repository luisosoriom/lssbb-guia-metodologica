"""Capítulo 37. Figuras conceptuales 37.1 y 37.2: estructura de pirámide
del mensaje a la dirección y el engaño de las barras con eje truncado."""
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch


def caja(ax, x, y, w, h, t, fc="white", tc="black", fs=6.6, b=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, fc=fc, ec="black",
                                boxstyle="round,pad=0.05"))
    ax.text(x + w / 2, y + h / 2, t, ha="center", va="center",
            fontsize=fs, color=tc, fontweight="bold" if b else None)


def linea(ax, a, b):
    ax.plot([a[0], b[0]], [a[1], b[1]], color="black", lw=0.8)


# Figura 37.1. Pirámide del mensaje
fig, ax = plt.subplots(figsize=(7, 3.3))
ax.set_xlim(0, 16.6)
ax.set_ylim(0, 7.4)
ax.axis("off")
caja(ax, 3.2, 5.6, 8.6, 1.3, "Mensaje principal: la respuesta y la "
     "decisión que se pide\n«El rendimiento subió 1.7 puntos (332 mil "
     "USD al año).\nPedimos aprobar la réplica en la planta 2.»",
     fc="0.3", tc="white", fs=6.6, b=True)
args = ["Argumento 1\nEl resultado es real\ny se sostiene",
        "Argumento 2\nEl beneficio está\nvalidado por finanzas",
        "Argumento 3\nLa réplica cuesta poco\ny se paga en 5 meses"]
datos = ["IC de la diferencia,\ncarta de control\nde 40 días",
         "Rango de 250 a\n420 mil USD,\nfirma de finanzas",
         "Inversión, plan\nde 8 semanas,\nriesgos"]
for i, (a, d) in enumerate(zip(args, datos)):
    x = 0.4 + i * 5
    caja(ax, x, 2.9, 4.2, 1.6, a, fc="0.85", fs=6.5)
    caja(ax, x + 0.3, 0.4, 3.6, 1.6, d, fs=6.2)
    linea(ax, (7.5, 5.5), (x + 2.1, 4.6))
    linea(ax, (x + 2.1, 2.8), (x + 2.1, 2.1))
ax.text(16.5, 6.25, "1 frase", fontsize=6, ha="right", style="italic")
ax.text(16.5, 3.7, "3 ideas", fontsize=6, ha="right", style="italic")
ax.text(16.5, 1.2, "evidencia", fontsize=6, ha="right", style="italic")
fig.tight_layout()
fig.savefig("fig37_01_piramide.png", dpi=300)

# Figura 37.2. Barras con eje truncado frente a eje desde cero
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.5, 2.6))
v, et = [68.3, 70.0], ["antes", "después"]
for a in (a1, a2):
    a.bar(et, v, color=["0.7", "0.3"], width=0.55)
    for i, x in enumerate(v):
        a.text(i, x + (0.05 if a is a1 else 1.5), f"{x:.1f} %",
               ha="center", fontsize=7)
    a.tick_params(labelsize=6.5)
    a.spines[["top", "right"]].set_visible(False)
a1.set_ylim(68, 70.3)
a1.set_title("(a) eje desde 68 %: la barra parece\ncasi 7 veces mayor",
             fontsize=7.5)
a2.set_ylim(0, 80)
a2.set_title("(b) eje desde cero y la diferencia\nescrita: +1.7 puntos",
             fontsize=7.5)
fig.tight_layout()
fig.savefig("fig37_02_eje_truncado.png", dpi=300)
