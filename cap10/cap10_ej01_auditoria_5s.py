"""Capítulo 10. Auditoría 5S antes y después: puntaje de 0 a 5 por S en
cuatro áreas, promedio por S, cumplimiento global y gráfico de radar.
Caso: taller de servicio automotriz de un concesionario."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

eses = ["Clasificar", "Ordenar", "Limpiar", "Estandarizar", "Disciplina"]
areas = ["Bahías de servicio", "Bodega de repuestos", "Lavado",
         "Recepción de vehículos"]
antes = pd.DataFrame([[2, 1, 2, 1, 1],
                      [1, 1, 2, 1, 1],
                      [2, 2, 3, 1, 1],
                      [2, 2, 2, 2, 1]], index=areas, columns=eses)
despues = pd.DataFrame([[4, 4, 4, 4, 3],
                        [4, 4, 4, 3, 3],
                        [5, 4, 4, 3, 3],
                        [4, 4, 4, 4, 3]], index=areas, columns=eses)
META = 4.0

resumen = pd.DataFrame({"antes": antes.mean(), "despues": despues.mean()})
print(resumen.round(2).to_string())
for nombre, tabla in (("antes", antes), ("después", despues)):
    print(f"Cumplimiento global {nombre}: "
          f"{tabla.values.sum() / (tabla.size * 5):.0%}")
bajo_meta = resumen.index[resumen.despues < META].tolist()
print(f"S bajo la meta de {META}: {', '.join(bajo_meta)}")

# Gráfico de radar: promedio por S antes, después y meta
angulos = np.linspace(0, 2 * np.pi, len(eses), endpoint=False).tolist()
cerrar = angulos + angulos[:1]
fig, ax = plt.subplots(figsize=(6, 4.6), subplot_kw={"polar": True})
for serie, estilo, etiqueta in [(resumen.antes, "--", "Antes"),
                                (resumen.despues, "-", "Después (12 sem.)")]:
    valores = serie.tolist() + serie.tolist()[:1]
    ax.plot(cerrar, valores, ls=estilo, color="black", lw=1.6,
            label=etiqueta)
    ax.fill(cerrar, valores, color="lightgray" if estilo == "-" else "none",
            alpha=0.6)
ax.plot(cerrar, [META] * len(cerrar), color="gray", lw=0.9, ls=":",
        label=f"Meta {META}")
for ang, s in zip(angulos, eses):      # valor "después" dentro del área
    ax.text(ang, resumen.despues[s] - 0.6, f"{resumen.despues[s]:.2f}",
            ha="center", va="center", fontsize=7.5, fontweight="bold")
ax.set_theta_offset(np.pi / 2)          # Clasificar arriba, sentido horario
ax.set_theta_direction(-1)
ax.set_rlabel_position(180 / len(eses))
ax.set_xticks(angulos, eses, fontsize=8.5)
ax.tick_params(axis="x", pad=8)
ax.set_ylim(0, 5)
ax.set_yticks([1, 2, 3, 4, 5], ["1", "2", "3", "4", "5"], fontsize=7)
ax.legend(frameon=False, fontsize=8, loc="upper right",
          bbox_to_anchor=(1.45, 1.1))
fig.tight_layout()
fig.savefig("cap10_auditoria_5s.png", dpi=300, bbox_inches="tight")
