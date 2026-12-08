"""Capítulo 36. Figuras conceptuales 36.1 a 36.5: hojas de ruta de DFSS,
diagrama P, dos fuentes de robustez, arreglo cruzado (interno por
externo) y función de pérdida de Taguchi."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch


def caja(ax, x, y, w, h, t, fc="white", tc="black", fs=6.6):
    ax.add_patch(FancyBboxPatch((x, y), w, h, fc=fc, ec="black",
                                boxstyle="round,pad=0.04"))
    ax.text(x + w / 2, y + h / 2, t, ha="center", va="center",
            fontsize=fs, color=tc)


def flecha(ax, a, b, lw=0.9):
    ax.annotate("", b, a, arrowprops=dict(arrowstyle="->", lw=lw))


# Figura 36.1. Hojas de ruta alineadas
fig, ax = plt.subplots(figsize=(7, 2.9))
ax.set_xlim(-2.6, 15.2)
ax.set_ylim(0, 6.2)
ax.axis("off")
filas = [("DMAIC\n(mejorar)", [(0, 3, "Definir"), (3, 3, "Medir"),
                               (6, 3, "Analizar"), (9, 3, "Mejorar"),
                               (12, 3, "Controlar")]),
         ("DMADV", [(0, 3, "Definir"), (3, 3, "Medir"),
                    (6, 3, "Analizar"), (9, 3, "Diseñar"),
                    (12, 3, "Verificar")]),
         ("DMADOV", [(0, 3, "Definir"), (3, 3, "Medir"),
                     (6, 3, "Analizar"), (9, 1.5, "Diseñar"),
                     (10.5, 1.5, "Optimizar"), (12, 3, "Verificar")]),
         ("IDOV", [(0, 6, "Identificar"), (6, 3, "Diseñar"),
                   (9, 3, "Optimizar"), (12, 3, "Validar")])]
for i, (nom, fases) in enumerate(filas):
    y = 4.9 - i * 1.45
    ax.text(-0.3, y + 0.45, nom, ha="right", va="center", fontsize=7,
            fontweight="bold")
    for x0, w, t in fases:
        fc = "0.85" if (i > 0 and t in ("Diseñar", "Optimizar",
                                         "Verificar", "Validar")) \
            else "white"
        caja(ax, x0 + 0.08, y, w - 0.16, 0.9, t, fc=fc,
             fs=6.2 if w < 2 else 6.8)
ax.text(7.5, 0.05, "las fases sombreadas son propias del diseño: "
        "se crea algo que no existía", ha="center", fontsize=6.5,
        style="italic")
fig.tight_layout()
fig.savefig("fig36_01_hojas_ruta.png", dpi=300)

# Figura 36.2. Diagrama P
fig, ax = plt.subplots(figsize=(7, 3.2))
ax.set_xlim(0, 15)
ax.set_ylim(0, 7)
ax.axis("off")
caja(ax, 5.6, 2.6, 3.8, 1.8, "Sistema\n(producto o proceso)\n"
     "función ideal", fc="0.85", fs=7.2)
caja(ax, 0.1, 2.9, 3.6, 1.2, "Señal (M)\nlo que el usuario\najusta "
     "o pide", fs=6.6)
flecha(ax, (3.8, 3.5), (5.5, 3.5), 1.2)
caja(ax, 11.2, 2.9, 3.6, 1.2, "Respuesta (Y)\nrequisito funcional",
     fs=6.6)
flecha(ax, (9.5, 3.5), (11.1, 3.5), 1.2)
caja(ax, 4.3, 5.4, 6.4, 1.3, "Factores de ruido: externos (ambiente, "
     "uso),\ninternos (desgaste) y de unidad a unidad\n(variación de "
     "fabricación)", fs=6.4)
flecha(ax, (7.5, 5.35), (7.5, 4.5), 1.2)
caja(ax, 4.3, 0.3, 6.4, 1.3, "Factores de control\nlos que el "
     "diseñador fija: dimensiones,\nmateriales, valores nominales",
     fs=6.4)
flecha(ax, (7.5, 1.65), (7.5, 2.5), 1.2)
caja(ax, 11.2, 0.5, 3.6, 1.2, "Estados de error\nsíntomas cuando Y\n"
     "se aleja de lo ideal", fs=6.4)
flecha(ax, (12.9, 2.85), (12.9, 1.75), 0.8)
fig.tight_layout()
fig.savefig("fig36_02_diagrama_p.png", dpi=300)

# Figura 36.3. Dos fuentes de robustez
fig, (a1, a2) = plt.subplots(1, 2, figsize=(7, 2.9))
x = np.linspace(0, 10, 300)
y = 10 * (1 - np.exp(-0.45 * x))
a1.plot(x, y, color="black", lw=1.2)
for x0, est in ((2.0, "-"), (7.5, "--")):
    lo, hi = x0 - 0.8, x0 + 0.8
    ylo, yhi = 10 * (1 - np.exp(-0.45 * np.array([lo, hi])))
    a1.fill_between([lo, hi], -1.5, -0.3, color="0.6")
    a1.plot([lo, lo, -0.2], [0, ylo, ylo], est, color="0.35", lw=0.7)
    a1.plot([hi, hi, -0.2], [0, yhi, yhi], est, color="0.35", lw=0.7)
    a1.annotate("", (0.3, yhi), (0.3, ylo),
                arrowprops=dict(arrowstyle="<->", lw=1.0))
a1.text(2.0, -1.65, "x₁", ha="center", va="top", fontsize=7)
a1.text(7.5, -1.65, "x₂", ha="center", va="top", fontsize=7)
a1.text(3.0, 5.6, "mucha variación en Y", fontsize=6, va="center")
a1.text(5.6, 10.5, "poca variación en Y", fontsize=6, va="center")
a1.text(5.0, 1.0, "la misma variación en X\n(barras grises) "
        "en dos puntos", fontsize=6, ha="center")
a1.set_xlim(-0.2, 10)
a1.set_ylim(-2.6, 11.3)
a1.set_xlabel("factor de control X", fontsize=7)
a1.set_ylabel("respuesta Y", fontsize=7)
a1.set_xticks([])
a1.set_yticks([])
a1.set_title("(a) aprovechar la no linealidad", fontsize=7.5)
ruido = np.array([-1, 1])
a2.plot(ruido, [6, 9], "o-", color="black", lw=1.1, ms=4,
        label="control en el nivel 1")
a2.plot(ruido, [7.2, 7.6], "s--", color="0.4", lw=1.1, ms=4,
        label="control en el nivel 2")
a2.set_xticks([-1, 1])
a2.set_xticklabels(["ruido bajo", "ruido alto"], fontsize=6.5)
a2.set_yticks([])
a2.set_ylabel("respuesta Y", fontsize=7)
a2.set_ylim(5, 10)
a2.legend(fontsize=6, frameon=False, loc="upper left")
a2.set_title("(b) interacción control × ruido", fontsize=7.5)
for a in (a1, a2):
    a.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("fig36_03_robustez.png", dpi=300)

# Figura 36.5. Pérdida cuadrática frente a la de portería
fig, ax = plt.subplots(figsize=(6.5, 2.8))
y = np.linspace(1.75, 2.25, 400)
m, d0, a0 = 2.0, 0.2, 1.0
ax.plot(y, a0 * ((y - m) / d0) ** 2, color="black", lw=1.2,
        label="pérdida cuadrática de Taguchi: L = k(y − m)²")
port = np.where(np.abs(y - m) > d0, a0, 0)
ax.plot(y, port, color="0.45", lw=1.2, ls="--",
        label="pérdida de portería: solo fuera de especificación")
for v in (m - d0, m, m + d0):
    ax.axvline(v, color="0.6", lw=0.6, ls=":")
ax.text(m + d0 + 0.006, 0.9, "A₀", fontsize=6.5)
ax.set_ylim(0, 2.25)
ax.set_xlim(1.75, 2.25)
ax.set_xticks([m - d0, m, m + d0])
ax.set_xticklabels(["m − Δ₀", "meta m", "m + Δ₀"], fontsize=6.5)
ax.set_yticks([])
ax.set_xlabel("característica de calidad y", fontsize=7)
ax.set_ylabel("pérdida", fontsize=7)
ax.legend(fontsize=6.3, frameon=False, loc="upper center")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("fig36_05_perdida.png", dpi=300)

# Figura 36.4. Arreglo cruzado: L8 interno por arreglo externo de ruido
fig, ax = plt.subplots(figsize=(7, 3.6))
ax.set_xlim(0, 14)
ax.set_ylim(-0.9, 11.6)
ax.axis("off")
L8 = ["1111111", "1112222", "1221122", "1222211",
      "2121212", "2122121", "2211221", "2212112"]
xs = [0.5 + 0.55 * j for j in range(7)]
for j, n in enumerate(["A", "B", "A×B", "C", "A×C", "B×C", "e"]):
    ax.text(xs[j], 8.55, n, ha="center", fontsize=5.8, rotation=90,
            va="bottom", fontweight="bold" if n in "ABC" else None)
for i, fila in enumerate(L8):
    yy = 7.8 - i * 0.9
    for j, v in enumerate(fila):
        ax.text(xs[j], yy, v, ha="center", va="center", fontsize=6.5,
                fontweight="bold" if j in (0, 1, 3) else None,
                color="black" if j in (0, 1, 3) else "0.5")
ax.add_patch(FancyBboxPatch((0.15, 1.15), 3.95, 7.1, fc="none",
                            ec="black", boxstyle="round,pad=0.05"))
ax.text(2.1, 0.85, "arreglo interno L8\n(factores de control)",
        ha="center", va="top", fontsize=6.6)
xr = [5.2 + 1.25 * k for k in range(4)]
for k, (p, tt) in enumerate(((1, 15), (3, 15), (1, 40), (3, 40))):
    ax.text(xr[k], 10.6, f"N{k + 1}", ha="center", fontsize=6.8,
            fontweight="bold")
    ax.text(xr[k], 9.85, f"{p} bar", ha="center", fontsize=6)
    ax.text(xr[k], 9.25, f"{tt} °C", ha="center", fontsize=6)
ax.add_patch(FancyBboxPatch((4.65, 9.0), 4.95, 2.35, fc="0.9",
                            ec="black", boxstyle="round,pad=0.05"))
ax.text(10.6, 10.2, "arreglo externo\n(ruido)", fontsize=6.6,
        va="center")
for i in range(8):
    yy = 7.8 - i * 0.9
    for k in range(4):
        ax.text(xr[k], yy, f"y{i + 1},{k + 1}", ha="center",
                va="center", fontsize=6)
    ax.text(10.4, yy, f"ȳ{i + 1}, s{i + 1}", ha="center", va="center",
            fontsize=6)
    ax.text(12.4, yy, f"S/N{i + 1}", ha="center", va="center",
            fontsize=6.3, fontweight="bold")
ax.text(10.4, 8.55, "media y\ndesviación", ha="center", fontsize=6,
        va="bottom")
ax.text(12.4, 8.55, "razón\nseñal-ruido", ha="center", fontsize=6,
        va="bottom")
ax.text(7.1, 0.85, "8 × 4 = 32 pruebas: cada combinación de control\n"
        "se somete a las mismas condiciones de ruido", ha="center",
        va="top", fontsize=6.6)
fig.tight_layout()
fig.savefig("fig36_04_arreglo_cruzado.png", dpi=300)
