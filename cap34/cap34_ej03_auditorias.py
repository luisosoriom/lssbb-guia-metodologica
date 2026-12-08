"""Capítulo 34. Auditorías por capas: cumplimiento por pregunta y por
capa durante 12 semanas, y las preguntas con más incumplimientos.
Caso: arneses eléctricos automotrices."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

rng = np.random.default_rng(346)
preguntas = {
    "Prueba eléctrica verificada con pieza patrón": 0.86,
    "Guía luminosa encendida y sin bloqueos": 0.97,
    "Ayuda visual vigente en la estación": 0.95,
    "Terminales del lote correcto en la estación": 0.93,
    "Arneses rechazados en la caja roja con llave": 0.90,
    "Operador capacitado según la matriz": 0.96,
    "Herramienta de crimpado con calibración vigente": 0.98,
    "Tablero hora por hora actualizado": 0.88}
# capa y frecuencia: auditorías por semana (el gerente, una cada 4)
capas = {"líder de equipo": 5, "supervisor": 3, "jefe de producción": 1,
         "gerente de planta": 0.25}
filas = []
for capa, frec in capas.items():
    for semana in range(12):
        n_aud = int(frec) if frec >= 1 else int((semana + 1) % 4 == 0)
        for _ in range(n_aud):
            for q, p in preguntas.items():
                filas.append((capa, semana + 1, q, rng.random() < p))
d = pd.DataFrame(filas, columns=["capa", "semana", "pregunta", "cumple"])
d.to_csv("cap34_auditorias.csv", index=False)

print(f"Respuestas registradas: {len(d)}; cumplimiento global: "
      f"{d.cumple.mean():.1%}")
por_q = d.groupby("pregunta").cumple.agg(["mean", "size"])
peor = por_q.sort_values("mean").head(3)
print("Preguntas con menor cumplimiento:")
for q, fila in peor.iterrows():
    print(f"  {fila['mean']:.1%}  {q}")
tabla = d.pivot_table(index="pregunta", columns="capa", values="cumple",
                      aggfunc="mean")[list(capas)]
tabla = tabla.loc[por_q.sort_values("mean").index]

fig, ax = plt.subplots(figsize=(7, 3.2))
im = ax.imshow(tabla.values * 100, cmap="Greys_r", vmin=70, vmax=100,
               aspect="auto")
for i in range(tabla.shape[0]):
    for j in range(tabla.shape[1]):
        v = tabla.values[i, j] * 100
        ax.text(j, i, f"{v:.0f}", ha="center", va="center", fontsize=6.5,
                color="white" if v < 85 else "black")
n_capa = d.groupby("capa").size() // len(preguntas)
ax.set_xticks(range(len(capas)),
              [f"{c}\n({n_capa[c]} auditorías)" for c in capas],
              fontsize=6.5)
ax.set_yticks(range(len(tabla)), tabla.index, fontsize=6.5)
cb = fig.colorbar(im, ax=ax, fraction=0.03)
cb.set_label("cumplimiento (%)", fontsize=6.5)
cb.ax.tick_params(labelsize=6)
fig.tight_layout()
fig.savefig("cap34_auditorias.png", dpi=300)
