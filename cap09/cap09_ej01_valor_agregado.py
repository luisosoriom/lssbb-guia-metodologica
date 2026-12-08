"""Capítulo 9. Análisis de valor agregado de un trámite: clasifica cada
actividad como valor agregado (VA), sin valor pero necesaria (tipo 1) o
desperdicio puro (tipo 2), calcula la eficiencia del ciclo del proceso y
suma las horas por tipo de desperdicio. Caso: licencia de funcionamiento
en un gobierno municipal."""
import pandas as pd
import matplotlib.pyplot as plt

actividades = pd.DataFrame([
    # actividad, horas, clase, desperdicio
    ("Recibir la solicitud en ventanilla", 0.3, "Tipo 1", ""),
    ("Esperar turno de revisión", 24.0, "Tipo 2", "Espera"),
    ("Revisar requisitos del expediente", 0.8, "VA", ""),
    ("Devolver expediente incompleto", 16.0, "Tipo 2", "Defectos"),
    ("Llevar el expediente a planificación", 8.0, "Tipo 2", "Transporte"),
    ("Esperar en la bandeja de planificación", 40.0, "Tipo 2", "Inventario"),
    ("Verificar uso de suelo", 0.7, "VA", ""),
    ("Copiar datos a tres sistemas", 1.5, "Tipo 2", "Sobreprocesamiento"),
    ("Programar inspección", 0.2, "Tipo 1", ""),
    ("Esperar la inspección", 48.0, "Tipo 2", "Espera"),
    ("Inspeccionar el local", 1.0, "VA", ""),
    ("Buscar firmas en tres oficinas", 6.0, "Tipo 2", "Movimiento"),
    ("Emitir y registrar la licencia", 0.5, "VA", ""),
    ("Archivar copia física", 0.3, "Tipo 1", ""),
], columns=["actividad", "horas", "clase", "desperdicio"])

tiempo_total = actividades.horas.sum()
por_clase = actividades.groupby("clase").horas.sum()
pce = por_clase["VA"] / tiempo_total
residuos = (actividades[actividades.clase == "Tipo 2"]
            .groupby("desperdicio").horas.sum().sort_values())
print(por_clase.round(1).to_string())
print(f"\nTiempo total del trámite = {tiempo_total:.1f} h")
print(f"Eficiencia del ciclo (PCE) = {pce:.1%}")
print(f"\nHoras de desperdicio puro por tipo:\n{residuos.to_string()}")

# Gráfico: composición del tiempo total y horas por tipo de desperdicio
fig, (a1, a2) = plt.subplots(2, 1, figsize=(7, 4.4),
                             gridspec_kw={"height_ratios": [1, 2.4]})
izq = 0
for clase, color, trama in [("VA", "black", ""), ("Tipo 1", "white", "///"),
                            ("Tipo 2", "lightgray", "")]:
    a1.barh(0, por_clase[clase], left=izq, color=color, hatch=trama,
            edgecolor="black", lw=0.6,
            label=f"{clase}: {por_clase[clase]:.1f} h")
    izq += por_clase[clase]
a1.set_xlim(0, tiempo_total)
a1.set_yticks([])
a1.set_title(f"Tiempo total {tiempo_total:.0f} h; eficiencia del ciclo "
             f"{pce:.1%}", fontsize=9)
a1.legend(frameon=False, fontsize=7.5, ncol=3, loc="upper center",
          bbox_to_anchor=(0.5, -0.35))
a2.barh(residuos.index, residuos, color="lightgray", edgecolor="black",
        lw=0.6, height=0.6)
for y, h in enumerate(residuos):
    a2.text(h + 1, y, f"{h:.1f} h", va="center", fontsize=8)
a2.set_xlabel("Horas de desperdicio puro (tipo 2)")
a2.set_xlim(0, residuos.max() * 1.15)
for ax in (a1, a2):
    ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap09_valor_agregado.png", dpi=300)
