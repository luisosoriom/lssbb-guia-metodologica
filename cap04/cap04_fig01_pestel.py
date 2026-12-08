"""Capítulo 4, figura 4.1. Mapa PESTEL de un operador logístico: cada
factor del entorno con su impacto (1 a 3) y si es oportunidad o amenaza."""
import matplotlib.pyplot as plt

factores = [  # (dimensión, factor, impacto 1-3, tipo)
    ("Político", "Controles fronterizos más lentos", 2, "Amenaza"),
    ("Económico", "Crecimiento del comercio electrónico", 3,
     "Oportunidad"),
    ("Económico", "Alza del costo del combustible", 2, "Amenaza"),
    ("Social", "Clientes que esperan entrega en 24 h", 3, "Amenaza"),
    ("Tecnológico", "Picking por radiofrecuencia a bajo costo", 3,
     "Oportunidad"),
    ("Ecológico", "Minoristas que exigen medir la huella", 1,
     "Oportunidad"),
    ("Legal", "Nueva norma que reduce la jornada laboral", 3, "Amenaza"),
]
trama = {"Oportunidad": ("white", "///"), "Amenaza": ("dimgray", "")}

fig, ax = plt.subplots(figsize=(7, 3.6))
for i, (dim, texto, imp, tipo) in enumerate(reversed(factores)):
    color, hatch = trama[tipo]
    ax.barh(i, imp, color=color, hatch=hatch, edgecolor="black", lw=0.6,
            height=0.62)
    ax.text(-0.08, i, f"{dim}: {texto}", ha="right", va="center",
            fontsize=8)
for tipo, (color, hatch) in trama.items():
    ax.barh(0, 0, color=color, hatch=hatch, edgecolor="black", label=tipo)
ax.set_xlim(0, 3.2)
ax.set_xticks([1, 2, 3], ["Bajo", "Medio", "Alto"])
ax.set_xlabel("Impacto en el negocio")
ax.set_yticks([])
ax.legend(frameon=False, fontsize=8, ncol=2, loc="lower center",
          bbox_to_anchor=(0.5, 1.0))
ax.spines[["top", "right", "left"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap04_pestel.png", dpi=300, bbox_inches="tight")
