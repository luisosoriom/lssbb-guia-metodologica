"""Capítulo 3. Diagnóstico de preparación para el cambio con ADKAR.
Datos simulados de una encuesta (escala 1 a 5) en un servicio de urgencias."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

ELEMENTOS = ["Conciencia", "Deseo", "Conocimiento", "Habilidad", "Refuerzo"]
UMBRAL = 3.0                 # promedio igual o menor: punto de barrera
rng = np.random.default_rng(2026)

# Promedios de referencia por grupo para simular las respuestas
perfil = {"Enfermería": ([4.2, 2.6, 3.2, 2.9, 2.8], 24),
          "Médicos": ([2.7, 3.1, 3.8, 3.6, 2.9], 14),
          "Admisión": ([4.3, 4.0, 2.5, 2.6, 3.0], 12)}
filas = []
for grupo, (medias, n) in perfil.items():
    datos = rng.normal(medias, 0.7, size=(n, 5)).round().clip(1, 5)
    filas.append(pd.DataFrame(datos, columns=ELEMENTOS).assign(grupo=grupo))
encuesta = pd.concat(filas, ignore_index=True)

resumen = encuesta.groupby("grupo", sort=False)[ELEMENTOS].mean().round(2)
print(resumen.to_string())

# Punto de barrera: primer elemento, en orden, con promedio <= umbral
print()
barreras = {}
for grupo, fila in resumen.iterrows():
    bajo = [e for e in ELEMENTOS if fila[e] <= UMBRAL]
    barreras[grupo] = bajo[0] if bajo else None
    print(f"{grupo}: punto de barrera = {barreras[grupo]}")

# Gráfico del perfil ADKAR de cada grupo
fig, ax = plt.subplots(figsize=(7, 3.4))
estilos = [("o", "-", "black"), ("s", "--", "dimgray"), ("^", ":", "gray")]
x = range(len(ELEMENTOS))
for (grupo, fila), (m, ls, c) in zip(resumen.iterrows(), estilos):
    ax.plot(x, fila.values, marker=m, ls=ls, color=c, lw=1.6, ms=7,
            label=grupo)
    b = ELEMENTOS.index(barreras[grupo])
    ax.annotate(f"Barrera: {grupo}", xy=(b, fila.iloc[b]),
                xytext=(b + 0.15, fila.iloc[b] - 0.45), fontsize=7.5,
                arrowprops=dict(arrowstyle="->", lw=0.7))
ax.axhline(UMBRAL, color="black", ls="-", lw=0.8)
ax.text(4.05, UMBRAL + 0.05, "umbral = 3", fontsize=7.5, va="bottom")
ax.set_xticks(list(x), ELEMENTOS)
ax.set_ylim(1.5, 5)
ax.set_ylabel("Promedio (escala 1 a 5)")
ax.legend(frameon=False, fontsize=8, loc="upper right", ncol=3)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap03_perfil_adkar.png", dpi=300)
