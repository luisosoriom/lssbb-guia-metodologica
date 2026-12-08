"""Capítulo 1, figuras 1.2 y 1.3: una y dos colas; desplazamiento de 1.5 sigma.
Escala de grises para impresión en blanco y negro."""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.stats import norm

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.edgecolor": "#555555", "axes.labelcolor": "#222222",
    "xtick.color": "#444444", "ytick.color": "#444444"})
NEGRO, GRIS, CLARO = "#1a1a1a", "#7a7a7a", "#d0d0d0"
OUT = "figuras/"
import os
os.makedirs(OUT, exist_ok=True)

# Figura 1.2: una cola y dos colas con límites a 3 sigma
x = np.linspace(-4.2, 4.2, 800)
fig, ax = plt.subplots(1, 2, figsize=(6.3, 2.6), sharey=True)
for k, (titulo, dos) in enumerate([("a) Dos límites (LIE y LSE)", True),
                                    ("b) Un solo límite (LSE)", False)]):
    a = ax[k]; a.plot(x, norm.pdf(x), color=NEGRO, lw=1.6)
    der = x >= 3; a.fill_between(x[der], norm.pdf(x[der]), color=GRIS, hatch="////", edgecolor=NEGRO, lw=0)
    a.axvline(3, color=NEGRO, ls="--", lw=1); a.text(3.05, 0.36, "LSE", fontsize=8)
    a.annotate("0.135 %", xy=(3.4, 0.004), xytext=(3.15, 0.12), fontsize=8,
               arrowprops=dict(arrowstyle="-", color=NEGRO, lw=0.8))
    if dos:
        izq = x <= -3; a.fill_between(x[izq], norm.pdf(x[izq]), color=GRIS, hatch="////", edgecolor=NEGRO, lw=0)
        a.axvline(-3, color=NEGRO, ls="--", lw=1); a.text(-3.85, 0.36, "LIE", fontsize=8)
        a.annotate("0.135 %", xy=(-3.4, 0.004), xytext=(-4.2, 0.12), fontsize=8, ha="left",
                   arrowprops=dict(arrowstyle="-", color=NEGRO, lw=0.8))
        a.text(0, 0.445, "Total fuera: 0.27 % = 2 700 ppm", ha="center", fontsize=8, bbox=dict(facecolor="white", edgecolor="none", pad=1), zorder=5)
    else:
        a.text(0, 0.445, "Total fuera: 0.135 % = 1 350 ppm", ha="center", fontsize=8, bbox=dict(facecolor="white", edgecolor="none", pad=1), zorder=5)
    a.set_title(titulo, fontsize=9, loc="left"); a.set_xlabel("Desviaciones estándar desde la media (z)")
    a.set_xticks(range(-4, 5)); a.set_ylim(0, 0.47); a.set_xlim(-4.4, 4.6)
ax[0].set_ylabel("Densidad")
fig.tight_layout(); fig.savefig(OUT + "fig1_2_colas.png", dpi=300); plt.close(fig)

# Figura 1.3: el desplazamiento de 1.5 sigma en un proceso de seis sigma
x = np.linspace(-7, 10.3, 1500)
fig, ax = plt.subplots(figsize=(6.3, 2.9))
ax.plot(x, norm.pdf(x), color=GRIS, lw=1.4, ls="--", label="Corto plazo: centrado")
ax.plot(x, norm.pdf(x, 1.5), color=NEGRO, lw=1.8, label="Largo plazo: media desplazada 1.5σ")
for lim, t in [(-6, "LIE = −6σ"), (6, "LSE = +6σ")]:
    ax.axvline(lim, color=NEGRO, lw=1); ax.text(lim, 0.455, t, ha="center", fontsize=8, bbox=dict(facecolor="white", edgecolor="none", pad=1), zorder=5)
ax.annotate("", xy=(1.5, 0.415), xytext=(0, 0.415), arrowprops=dict(arrowstyle="->", lw=1.2, color=NEGRO))
ax.text(0.75, 0.428, "1.5σ", ha="center", fontsize=8)
ax.annotate("", xy=(6, 0.012), xytext=(1.5, 0.012), arrowprops=dict(arrowstyle="<->", lw=1, color=NEGRO))
ax.text(4.3, 0.03, "quedan 4.5σ hasta el LSE", ha="center", fontsize=8, bbox=dict(facecolor="white", edgecolor="none", pad=1), zorder=5)
ax.annotate("Cola derecha más allá de 4.5σ:\n3.4 defectos por millón", xy=(6.05, 0.0005), xytext=(6.25, 0.20),
            fontsize=8, ha="left", arrowprops=dict(arrowstyle="->", lw=0.9, color=NEGRO))
ax.annotate("Cola izquierda a 7.5σ:\nprácticamente cero", xy=(-6.05, 0.0005), xytext=(-5.85, 0.20),
            fontsize=8, ha="left", arrowprops=dict(arrowstyle="->", lw=0.9, color=NEGRO))
ax.set_xticks(range(-6, 8)); ax.set_ylim(0, 0.48); ax.set_xlim(-7, 10.3)
ax.set_xlabel("Desviaciones estándar respecto del centro de la especificación"); ax.set_ylabel("Densidad")
ax.text(-1.1, 0.30, "Corto plazo:\ncentrado", ha="right", fontsize=8, color=GRIS)
ax.text(2.5, 0.30, "Largo plazo:\nmedia desplazada 1.5σ", ha="left", fontsize=8)
fig.tight_layout(); fig.savefig(OUT + "fig1_3_desplazamiento.png", dpi=300); plt.close(fig)
print("listo")
