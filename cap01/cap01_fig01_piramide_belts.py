"""Figura 1.1: pirámide de niveles de Six Sigma en perspectiva 3D. Escala de grises."""
import os
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

niveles = [  # de la base a la punta
    ("White Belt", "Conoce los conceptos básicos y el vocabulario"),
    ("Yellow Belt", "Participa en proyectos y aporta datos del proceso"),
    ("Green Belt", "Lidera proyectos acotados, a tiempo parcial"),
    ("Black Belt", "Lidera proyectos complejos a tiempo completo\ny forma a los Green Belts"),
    ("Master\nBlack Belt", "Forma y asesora a los Black Belts\ny guía el programa"),
]
cortes = [0.0, 0.17, 0.34, 0.51, 0.67, 1.0]       # alturas relativas de cada franja
A = np.array([0.0, 6.2])                            # punta
L, F, R = np.array([-4.6, 0.0]), np.array([2.4, -0.9]), np.array([4.3, 0.55])
p = lambda base, t: base + (A - base) * t          # punto sobre la arista hacia la punta

claro = ["#ececec", "#dcdcdc", "#ececec", "#2b2b2b", "#dcdcdc"]
lateral = ["#bdbdbd", "#a9a9a9", "#bdbdbd", "#111111", "#a9a9a9"]
os.makedirs("figuras", exist_ok=True)
fig, ax = plt.subplots(figsize=(6.6, 4.6))
sombra = [L + [0.5, -0.35], F + [0.9, -0.35], R + [1.6, -0.2], R + [0.4, 0.1]]
ax.add_patch(Polygon(sombra, closed=True, facecolor="#f0f0f0", edgecolor="none", zorder=0))
for k, (nombre, rol) in enumerate(niveles):
    t0, t1 = cortes[k], cortes[k + 1]
    frente = [p(L, t0), p(F, t0), p(F, t1), p(L, t1)]
    lado = [p(F, t0), p(R, t0), p(R, t1), p(F, t1)]
    ax.add_patch(Polygon(frente, closed=True, facecolor=claro[k], edgecolor="white", lw=1.8))
    ax.add_patch(Polygon(lado, closed=True, facecolor=lateral[k], edgecolor="white", lw=1.8))
    tm = t0 + (t1 - t0) * (0.42 if k == 4 else 0.5)
    c = (p(L, tm) + p(F, tm)) / 2
    bb = nombre == "Black Belt"
    ax.text(c[0], c[1], nombre, ha="center", va="center", fontsize=8 if k < 4 else 7.5,
            fontweight="bold", color="white" if bb else "#1a1a1a", linespacing=1.0)
    yt = (p(R, t0)[1] + p(R, t1)[1]) / 2 + 0.05
    xr = (p(R, t0)[0] + p(R, t1)[0]) / 2
    ax.plot([xr + 0.1, 5.3], [yt, yt], color="#8a8a8a", lw=0.6)
    ax.text(5.4, yt, rol, ha="left", va="center", fontsize=7.5, color="#1a1a1a", linespacing=1.15)
c_bb = (p(L, 0.59) + p(F, 0.59)) / 2
ax.annotate("Nivel de\neste libro", xy=(p(L, 0.59)[0] + 0.35, p(L, 0.59)[1]), xytext=(-5.6, 4.6),
            fontsize=8.5, fontweight="bold", ha="center",
            arrowprops=dict(arrowstyle="->", lw=1.2, color="#1a1a1a"))
ax.annotate("", xy=(-5.6, 3.7), xytext=(-5.6, 0.3), arrowprops=dict(arrowstyle="->", lw=0.8, color="#7a7a7a"))
ax.text(-5.8, 2.0, "Mayor dominio estadístico\ny de liderazgo", rotation=90, ha="right", va="center",
        fontsize=7, color="#555555")
ax.set_xlim(-6.6, 11.2); ax.set_ylim(-1.4, 6.4); ax.set_aspect("equal"); ax.axis("off")
fig.tight_layout(); fig.savefig("figuras/fig1_1_piramide.png", dpi=300, bbox_inches="tight", pad_inches=0.05); plt.close(fig)
print("listo")
