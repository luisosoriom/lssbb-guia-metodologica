"""Capítulo 4. Mapa de partes interesadas (poder e interés) y estrategia
de gestión para cada cuadrante. Caso: operador logístico."""
import pandas as pd
import matplotlib.pyplot as plt

# Calificaciones de 1 a 10 dadas por tres integrantes del equipo
datos = pd.DataFrame({
    "parte": ["Gerente general", "Gerente de operaciones", "Jefe de bodega",
              "Operarios de picking", "Cliente minorista principal",
              "Área de TI", "Área financiera", "Transportistas",
              "Auditoría interna"],
    "poder": [[9, 10, 9], [8, 8, 9], [6, 7, 6], [3, 4, 3], [8, 9, 8],
              [6, 5, 6], [7, 7, 8], [2, 3, 2], [5, 4, 4]],
    "interes": [[4, 5, 4], [9, 9, 8], [9, 8, 9], [8, 9, 8], [8, 7, 8],
                [4, 3, 4], [3, 4, 3], [3, 2, 3], [2, 3, 2]],
})
datos["poder"] = datos.poder.apply(lambda v: sum(v) / len(v))
datos["interes"] = datos.interes.apply(lambda v: sum(v) / len(v))

CORTE = 5.5          # punto medio de la escala de 1 a 10
def cuadrante(f):
    if f.poder >= CORTE and f.interes >= CORTE:
        return "Jugador clave: gestionar de cerca"
    if f.poder >= CORTE:
        return "Latente: mantener satisfecho"
    if f.interes >= CORTE:
        return "Defensor: mantener informado"
    return "Apático: monitorear"
datos["estrategia"] = datos.apply(cuadrante, axis=1)
print(datos.sort_values(["estrategia", "poder"], ascending=[True, False])
      .round(1).to_string(index=False))

# Gráfico: cada parte interesada ubicada en la matriz poder-interés
fig, ax = plt.subplots(figsize=(7, 4.6))
ax.axvline(CORTE, color="black", lw=0.8)
ax.axhline(CORTE, color="black", lw=0.8)
ax.scatter(datos.interes, datos.poder, s=40, color="black", zorder=3)
ajuste = {"Gerente general": (-6, 4, "right"),       # evita cruces
          "Cliente minorista principal": (-6, -3, "right"),
          "Gerente de operaciones": (0, 8, "center")}
for _, f in datos.iterrows():
    dx, dy, ha = ajuste.get(f.parte, (5, 4, "left"))
    ax.annotate(f.parte, (f.interes, f.poder), xytext=(dx, dy),
                textcoords="offset points", fontsize=7.5, ha=ha)
for x, y, t in [(1.2, 9.9, "LATENTES\nmantener satisfechos"),
                (5.8, 9.9, "JUGADORES CLAVE\ngestionar de cerca"),
                (1.2, 1.6, "APÁTICOS\nmonitorear"),
                (5.8, 1.6, "DEFENSORES\nmantener informados")]:
    ax.text(x, y, t, fontsize=7.5, color="dimgray", va="top",
            fontweight="bold")
ax.set_xlim(1, 10.5)
ax.set_ylim(1, 10.5)
ax.set_xlabel("Interés en el proyecto (1 a 10)")
ax.set_ylabel("Poder sobre el proyecto (1 a 10)")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap04_mapa_partes_interesadas.png", dpi=300)
