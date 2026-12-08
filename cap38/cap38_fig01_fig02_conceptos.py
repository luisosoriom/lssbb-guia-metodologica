"""Capítulo 38. Figuras conceptuales 38.1 y 38.2: cronograma del
proyecto con sus revisiones de fase y árbol Y = f(X) del caso."""
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

# Figura 38.1. Cronograma del proyecto
fases = [("Definir", 0, 3), ("Medir", 3, 5), ("Analizar", 8, 4),
         ("Mejorar", 12, 6), ("Controlar", 18, 4),
         ("Seguimiento", 22, 26)]
fig, ax = plt.subplots(figsize=(7, 2.6))
for i, (f, ini, dur) in enumerate(fases):
    y = len(fases) - 1 - i
    gris = "0.85" if f == "Seguimiento" else "0.45"
    ax.barh(y, dur, left=ini, color=gris, edgecolor="black", lw=0.5,
            height=0.55)
    if f != "Seguimiento":
        ax.plot(ini + dur, y, "D", color="black", ms=5)
    ax.text(ini + dur / 2, y, f, ha="center", va="center", fontsize=6.5,
            color="white" if gris == "0.45" else "black")
ax.text(22.5, 4.75, "◆ revisión de fase (tollgate)", fontsize=6.3)
ax.set_yticks([])
ax.set_xticks(range(0, 50, 4))
ax.set_xlabel("semana", fontsize=7)
ax.set_xlim(0, 48)
ax.tick_params(labelsize=6.5)
ax.spines[["top", "right", "left"]].set_visible(False)
fig.tight_layout()
fig.savefig("fig38_01_cronograma.png", dpi=300)


def caja(ax, x, y, w, h, t, fc="white", tc="black", fs=6.4):
    ax.add_patch(FancyBboxPatch((x, y), w, h, fc=fc, ec="black",
                                boxstyle="round,pad=0.04"))
    ax.text(x + w / 2, y + h / 2, t, ha="center", va="center",
            fontsize=fs, color=tc)


# Figura 38.2. Árbol Y = f(X)
fig, ax = plt.subplots(figsize=(7, 3.4))
ax.set_xlim(0, 16)
ax.set_ylim(0, 7.6)
ax.axis("off")
caja(ax, 5.3, 6.3, 5.4, 1.0, "Y: merma de cerveza en la línea 3\n"
     "2.80 % → meta 1.5 % o menos", fc="0.3", tc="white", fs=6.8)
ys = [("y1: espuma en el llenado\n1.15 %", ["T: temperatura de la "
       "cerveza", "P: contrapresión", "V: velocidad (sin efecto)"]),
      ("y2: rechazo por bajo nivel\n0.62 %", ["Sensor de nivel "
       "descalibrado", "Espuma que engaña al sensor"]),
      ("y3: arranques y cambios\n0.50 %", ["Purga sin estándar",
                                            "Cambio de formato largo"]),
      ("y4: latas dañadas\n0.31 %", ["Guías del transportador",
                                     "Acumulación en la mesa"])]
for i, (t, xs) in enumerate(ys):
    x = 0.2 + i * 4
    caja(ax, x, 4.1, 3.6, 1.0, t, fc="0.85", fs=6.3)
    ax.plot([8, x + 1.8], [6.25, 5.15], color="black", lw=0.7)
    for j, xx in enumerate(xs):
        caja(ax, x + 0.2, 2.6 - j * 1.05, 3.2, 0.8, xx, fs=5.9)
        ax.plot([x + 0.1, x + 0.1, x + 0.2],
                [4.05, 3.0 - j * 1.05, 3.0 - j * 1.05], color="black",
                lw=0.6)
fig.tight_layout()
fig.savefig("fig38_02_arbol_yx.png", dpi=300)
