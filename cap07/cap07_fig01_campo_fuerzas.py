"""Capítulo 7, figura 7.1. Análisis de campo de fuerzas (Lewin) para
implantar un protocolo de cadena de frío. La longitud de cada flecha es
la fuerza calificada por el equipo de 1 a 5."""
import matplotlib.pyplot as plt

impulsoras = [("Reclamos y notas de crédito del cliente", 5),
              ("Apoyo del gerente de exportaciones", 4),
              ("Datos de temperatura que prueban el problema", 4),
              ("Bajo costo de los registradores de temperatura", 2)]
restrictivas = [("Agente de carga fuera del control de la empresa", 4),
                ("Costumbre de cargar sin preenfriar en picos", 4),
                ("Más tiempo de despacho en temporada alta", 3),
                ("Desconfianza del personal en los registradores", 2)]
K = 1.6                                    # escala: unidades por punto

fig, ax = plt.subplots(figsize=(7, 3.8))
for i, (texto, f) in enumerate(impulsoras):
    y = 3 - i
    ax.annotate("", xy=(-0.1, y), xytext=(-f * K, y),
                arrowprops=dict(arrowstyle="-|>", lw=2.2, color="black"))
    ax.text(-0.3, y + 0.18, f"{texto} ({f})", ha="right", fontsize=7)
for i, (texto, f) in enumerate(restrictivas):
    y = 3 - i
    ax.annotate("", xy=(0.1, y), xytext=(f * K, y),
                arrowprops=dict(arrowstyle="-|>", lw=2.2, color="dimgray",
                                ls="--"))
    ax.text(0.3, y + 0.18, f"({f}) {texto}", ha="left", fontsize=7)
ax.plot([0, 0], [-0.4, 3.5], color="black", lw=2)
ax.text(0, 3.65, "Situación actual", ha="center", fontsize=8,
        fontweight="bold")
ax.text(-9.5, 3.65, "Fuerzas impulsoras →", fontsize=8, fontweight="bold")
ax.text(9.5, 3.65, "← Fuerzas restrictivas", fontsize=8,
        fontweight="bold", ha="right")
suma_i = sum(f for _, f in impulsoras)
suma_r = sum(f for _, f in restrictivas)
ax.text(-9.5, -0.7, f"Total: {suma_i}", fontsize=8, fontweight="bold")
ax.text(9.5, -0.7, f"Total: {suma_r}", fontsize=8, fontweight="bold",
        ha="right")
ax.set_xlim(-9.8, 9.8)
ax.set_ylim(-0.9, 3.9)
ax.axis("off")
fig.tight_layout()
fig.savefig("cap07_campo_fuerzas.png", dpi=300)
