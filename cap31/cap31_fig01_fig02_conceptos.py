"""Capítulo 31. Figuras conceptuales 31.1 y 31.2: el ciclo del piloto
con sus decisiones y el plan de despliegue por fases del caso."""
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

# Figura 31.1. Del piloto al despliegue
fig, ax = plt.subplots(figsize=(7, 2.6))
ax.set_xlim(0, 14)
ax.set_ylim(-0.3, 4.8)
ax.axis("off")
cajas = [(0.2, "Diseñar el\npiloto\n(criterios de\néxito antes)"),
         (2.9, "Preparar\n(capacitar,\nAMEF de la\nsolución)"),
         (5.6, "Ejecutar y\nmedir\n(Y, X y\ncontramétricas)"),
         (8.3, "Evaluar\n(¿cumple los\ncriterios?)")]
for x, t in cajas:
    ax.add_patch(FancyBboxPatch((x, 1.6), 2.2, 1.9, fc="white",
                                ec="black", boxstyle="round,pad=0.05"))
    ax.text(x + 1.1, 2.55, t, ha="center", va="center", fontsize=6.8)
for x in (2.45, 5.15, 7.85):
    ax.annotate("", (x + 0.4, 2.55), (x, 2.55),
                arrowprops=dict(arrowstyle="->", lw=0.9))
ax.add_patch(FancyBboxPatch((11.2, 3.1), 2.6, 1.3, fc="0.85",
                            ec="black", boxstyle="round,pad=0.05"))
ax.text(12.5, 3.75, "Sí: desplegar\npor fases", ha="center",
        va="center", fontsize=6.8)
ax.add_patch(FancyBboxPatch((11.2, 0.5), 2.6, 1.6, fc="white",
                            ec="black", boxstyle="round,pad=0.05"))
ax.text(12.5, 1.3, "No: ajustar y\nrepetir, o volver\na analizar",
        ha="center", va="center", fontsize=6.8)
ax.annotate("", (11.15, 3.75), (10.55, 3.0),
            arrowprops=dict(arrowstyle="->", lw=0.9))
ax.annotate("", (11.15, 1.3), (10.55, 2.1),
            arrowprops=dict(arrowstyle="->", lw=0.9))
ax.annotate("", (1.3, 1.55), (12.5, 0.45),
            arrowprops=dict(arrowstyle="->", lw=0.8, ls="--",
                            connectionstyle="arc3,rad=-0.12"))
ax.text(6.9, 0.0, "aprendizaje del ciclo", fontsize=6.5, ha="center",
        style="italic")
fig.tight_layout()
fig.savefig("fig31_01_ciclo_piloto.png", dpi=300)

# Figura 31.2. Plan de despliegue por fases (semanas)
tareas = [("Piloto en la planta 1", 0, 4, "0.35"),
          ("Evaluación y revisión de fase", 4, 1, "black"),
          ("Compra e instalación, planta 2", 5, 5, "0.6"),
          ("Capacitación y arranque, planta 2", 9, 3, "0.6"),
          ("Verificación de la transferencia", 12, 2, "black"),
          ("Compra e instalación, planta 3", 14, 5, "0.85"),
          ("Capacitación y arranque, planta 3", 18, 3, "0.85"),
          ("Plan de control y entrega al dueño", 21, 3, "white")]
fig, ax = plt.subplots(figsize=(7, 2.7))
for j, (t, ini, dur, c) in enumerate(tareas):
    ax.barh(j, dur, left=ini, color=c, ec="black", height=0.55, lw=0.6)
ax.set_yticks(range(len(tareas)), [t[0] for t in tareas])
ax.invert_yaxis()
for x, t in ((5, "tollgate"), (14, "decisión planta 3")):
    ax.axvline(x, color="black", ls=":", lw=0.8)
    ax.text(x + 0.2, 7.6, t, fontsize=6, style="italic")
ax.set_xlabel("semana", fontsize=7)
ax.set_xlim(0, 25)
ax.tick_params(labelsize=6.5)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("fig31_02_despliegue.png", dpi=300)
