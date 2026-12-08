"""Capítulo 15. Figura: red de actividades (actividad en el nodo) con la
pasada hacia adelante y hacia atrás, las holguras y la ruta crítica.
Ejemplo didáctico de seis actividades; duraciones esperadas en semanas."""
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

act = {  # id: (nombre, duración esperada te, predecesoras)
    "A": ("Charter", 2, []), "B": ("Recolectar datos", 4, ["A"]),
    "C": ("Estudio de medición", 2, ["A"]),
    "D": ("Análisis", 4, ["B", "C"]),
    "E": ("Capacitación", 3, ["C"]), "F": ("Piloto", 3, ["D", "E"])}
ES, EF, LS, LF = {}, {}, {}, {}
for i, (_, d, pre) in act.items():                 # pasada hacia adelante
    ES[i] = max([EF[p] for p in pre], default=0)
    EF[i] = ES[i] + d
T = max(EF.values())
for i in reversed(list(act)):                      # pasada hacia atrás
    suc = [j for j in act if i in act[j][2]]
    LF[i] = min([LS[j] for j in suc], default=T)
    LS[i] = LF[i] - act[i][1]
H = {i: LS[i] - ES[i] for i in act}

pos = {"A": (0.0, 2.0), "B": (2.6, 3.4), "C": (2.6, 0.6),
       "D": (5.2, 3.4), "E": (5.2, 0.6), "F": (7.8, 2.0)}
w, h = 2.05, 1.35
fig, ax = plt.subplots(figsize=(7, 4.5))


def nodo(x, y, celdas, nombre, critica):
    """Nodo de 3 filas: ES | te | EF, nombre, LS | holgura | LF."""
    lw = 1.8 if critica else 0.8
    ax.add_patch(Rectangle((x, y), w, h, fc="white", ec="black", lw=lw))
    ax.add_patch(Rectangle((x, y + h / 3), w, h / 3, ec="black", lw=0.6,
                           fc="0.82" if critica else "white"))
    for k in (1, 2):
        for yy in (y, y + 2 * h / 3):
            ax.plot([x + k * w / 3] * 2, [yy, yy + h / 3], color="black",
                    lw=0.6)
    for fila, yy in ((0, y + 5 * h / 6), (1, y + h / 6)):
        for k, v in enumerate(celdas[fila]):
            ax.text(x + (k + 0.5) * w / 3, yy, v, ha="center",
                    va="center", fontsize=7.5,
                    fontweight="bold" if (fila == 1 and k == 1) else None)
    ax.text(x + w / 2, y + h / 2, nombre, ha="center", va="center",
            fontsize=7, fontweight="bold" if critica else None)


for i, (nom, d, pre) in act.items():
    x, y = pos[i]
    nodo(x, y, [(ES[i], d, EF[i]), (LS[i], f"H = {H[i]}", LF[i])],
         f"{i}. {nom}", H[i] == 0)
    for p in pre:                                  # flechas de precedencia
        critica = H[i] == 0 and H[p] == 0 and EF[p] == ES[i]
        (xp, yp), (xi, yi) = pos[p], pos[i]
        ax.annotate("", xy=(xi, yi + h / 2), xytext=(xp + w, yp + h / 2),
                    arrowprops=dict(arrowstyle="-|>", color="black",
                                    lw=2.0 if critica else 0.8,
                                    ls="-" if critica else (0, (3, 2))))
ax.text(pos["F"][0] + w / 2, pos["F"][1] + h + 0.12,
        f"Fin del proyecto: semana {T}", ha="center", va="bottom",
        fontsize=8, fontweight="bold")
# Clave de lectura del nodo
nodo(0.0, -1.45, [("ES", "te", "EF"), ("LS", "H", "LF")], "Actividad",
     False)
ax.text(2.3, -0.78, "ES, EF: inicio y fin más tempranos (hacia adelante)\n"
        "LS, LF: inicio y fin más tardíos (hacia atrás)\n"
        "H: holgura = LS − ES · te: duración esperada\n"
        "Borde grueso y flecha continua: ruta crítica (H = 0)",
        va="center", fontsize=7.5)
ax.set_xlim(-0.1, 9.95)
ax.set_ylim(-1.6, 4.9)
ax.set_aspect("equal")
ax.axis("off")
fig.tight_layout()
fig.savefig("cap15_red_ruta_critica.png", dpi=300)
print("Ruta crítica:", " → ".join(i for i in act if H[i] == 0), "T =", T)
