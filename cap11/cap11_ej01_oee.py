"""Capítulo 11. Efectividad global del equipo (OEE) y cascada de pérdidas
de un turno. Caso: línea de pan de molde de una panificadora industrial."""
import matplotlib.pyplot as plt

turno = 480                 # minutos del turno
paradas_planificadas = 30   # limpieza programada y alimentación
averias = 35
cambios_formato = 55
ciclo_ideal = 0.5           # minutos por unidad (120 unidades por hora)
producidas = 612
buenas = 588

planificado = turno - paradas_planificadas
operativo = planificado - averias - cambios_formato
disponibilidad = operativo / planificado
rendimiento = producidas * ciclo_ideal / operativo
calidad = buenas / producidas
oee = disponibilidad * rendimiento * calidad

print(f"Disponibilidad = {operativo} / {planificado} = {disponibilidad:.3f}")
print(f"Rendimiento = {producidas} x {ciclo_ideal} / {operativo} = "
      f"{rendimiento:.3f}")
print(f"Calidad = {buenas} / {producidas} = {calidad:.3f}")
print(f"OEE = {oee:.3f}")

# Cascada: del tiempo planificado al tiempo productivo efectivo (minutos)
perdidas = {"Averías": averias, "Cambios de formato": cambios_formato,
            "Velocidad y\nparadas menores": operativo - producidas
            * ciclo_ideal,
            "Defectos": (producidas - buenas) * ciclo_ideal}
efectivo = buenas * ciclo_ideal
fig, ax = plt.subplots(figsize=(7, 3.6))
ax.bar(0, planificado, color="lightgray", edgecolor="black", lw=0.6)
ax.text(0, planificado + 6, f"{planificado}", ha="center", fontsize=8)
nivel = planificado
for i, (nombre, minutos) in enumerate(perdidas.items(), start=1):
    nivel -= minutos
    ax.bar(i, minutos, bottom=nivel, color="white", hatch="///",
           edgecolor="black", lw=0.6)
    ax.text(i, nivel + minutos + 6, f"−{minutos:.0f}", ha="center",
            fontsize=8)
ax.bar(5, efectivo, color="dimgray", edgecolor="black", lw=0.6)
ax.text(5, efectivo / 2, f"{efectivo:.0f} min\nOEE {oee:.1%}",
        ha="center", va="center", color="white", fontsize=8.5,
        fontweight="bold")
ax.set_xticks(range(6), ["Tiempo\nplanificado", *perdidas,
                         "Tiempo\nproductivo"], fontsize=7.5)
ax.set_ylabel("Minutos por turno")
ax.set_ylim(0, planificado * 1.12)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap11_oee.png", dpi=300)
