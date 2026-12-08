"""Capítulo 8. Evaluación de un programa de capacitación con los cuatro
niveles de Kirkpatrick y el ROI de Phillips. Caso: hotel urbano."""
import matplotlib.pyplot as plt

costos = {"Diseño del programa": 2_000, "Instructor": 3_000,
          "Horas del personal": 4_800, "Materiales": 700}
habitaciones_mes = 3_600
defectos_antes, defectos_despues = 0.12, 0.05   # nivel 4: resultados
costo_defecto = 6.0                 # dólares de repaso por habitación
quejas_menos_mes, costo_queja = 18, 25.0
atribucion = 0.70        # parte de la mejora atribuida a la capacitación

ahorro_defectos = ((defectos_antes - defectos_despues) * habitaciones_mes
                   * 12 * costo_defecto)
ahorro_quejas = quejas_menos_mes * 12 * costo_queja
beneficio = (ahorro_defectos + ahorro_quejas) * atribucion
costo = sum(costos.values())
roi = (beneficio - costo) / costo
bcr = beneficio / costo

print(f"Beneficio anual bruto = {ahorro_defectos + ahorro_quejas:,.0f}")
print(f"Beneficio atribuido a la capacitación = {beneficio:,.0f}")
print(f"Costo total del programa = {costo:,.0f}")
print(f"Razón beneficio-costo = {bcr:.2f}")
print(f"ROI = {roi:.0%}")

# Gráfico: costos apilados frente al beneficio atribuido
fig, ax = plt.subplots(figsize=(7, 2.6))
izquierda = 0
tramas = ["", "///", "...", "xxx"]
for (nombre, valor), trama in zip(costos.items(), tramas):
    ax.barh("Costo", valor, left=izquierda, color="white", hatch=trama,
            edgecolor="black", lw=0.6, label=nombre)
    izquierda += valor
ax.barh("Beneficio\natribuido", beneficio, color="dimgray",
        edgecolor="black", lw=0.6)
ax.text(beneficio + 200, 1, f"{beneficio:,.0f}", va="center", fontsize=8)
ax.text(costo + 200, 0, f"{costo:,.0f}", va="center", fontsize=8)
ax.text(beneficio, -0.75, f"ROI = {roi:.0%}   BCR = {bcr:.2f}",
        ha="right", fontsize=9, fontweight="bold")
ax.set_xlim(0, beneficio * 1.15)
ax.set_ylim(-1, 1.6)
ax.xaxis.set_major_formatter(lambda v, _: f"{v:,.0f}")
ax.set_xlabel("Dólares por año")
ax.legend(frameon=False, fontsize=7, ncol=4, loc="upper center",
          bbox_to_anchor=(0.5, 1.28))
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap08_roi_capacitacion.png", dpi=300, bbox_inches="tight")
