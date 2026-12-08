"""Capítulo 26. Pareto de los defectos de la prueba funcional y diagrama
de causa y efecto (Ishikawa) del defecto principal. Caso: ensamble de
tarjetas electrónicas."""
import pandas as pd
import matplotlib.pyplot as plt

# 1. Pareto de los defectos de un mes (tarjetas rechazadas)
d = pd.Series({"soldadura abierta J4": 212, "puente de soldadura": 61,
               "componente faltante": 38, "polaridad invertida": 22,
               "componente dañado": 17, "otros": 14})
p = pd.DataFrame({"n": d, "%": d / d.sum() * 100})
p["% acum."] = p["%"].cumsum()
print(p.round(1).to_string())

# 2. Causas posibles del defecto principal, agrupadas en 6M
causas = {
    "Método": ["perfil del horno\nsin validar", "orden de carga"],
    "Máquina": ["horno de reflujo:\nzona 5 inestable",
                "sin soporte\ncentral"],
    "Material": ["tarjeta delgada\n(1.0 mm)", "pasta vencida"],
    "Mano de obra": ["operador nuevo", "sin inspección\nvisual"],
    "Medición": ["prueba funcional\ncon falsos rechazos"],
    "Medio": ["humedad del\nalmacén"]}

# 3. Diagrama de causa y efecto
fig, ax = plt.subplots(figsize=(7, 3.4))
ax.annotate("", (9.0, 0), (0.2, 0),
            arrowprops=dict(arrowstyle="-|>", lw=1.4, color="black"))
ax.text(9.1, 0, "Soldadura\nabierta en J4\n(212 tarjetas)", va="center",
        fontsize=7, fontweight="bold")
pos = [(2.0, 1), (4.6, 1), (7.2, 1), (2.0, -1), (4.6, -1), (7.2, -1)]
for (x, lado), (rama, lista) in zip(pos, causas.items()):
    y0 = 2.3 * lado
    ax.plot([x - 1.2, x], [y0, 0], color="black", lw=1)
    ax.text(x - 1.25, y0 + 0.28 * lado, rama, ha="center", fontsize=7,
            fontweight="bold", va="center")
    for k, c in enumerate(lista):
        t = (k + 1) / (len(lista) + 1)
        xc, yc = x - 1.2 * (1 - t), y0 * (1 - t)
        ax.plot([xc - 0.9, xc], [yc, yc], color="0.4", lw=0.7)
        ax.text(xc - 0.95, yc, c, ha="right", va="center", fontsize=5.8)
ax.set_xlim(-1.2, 10.6)
ax.set_ylim(-2.9, 2.9)
ax.axis("off")
fig.tight_layout()
fig.savefig("cap26_ishikawa.png", dpi=300)
