"""Capítulo 27. Matriz de esfuerzo e impacto de las ideas generadas y
análisis de sensibilidad de la matriz ponderada: ¿la decisión cambia si
los pesos de los criterios cambian un poco? Caso: transporte urbano."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

rng = np.random.default_rng(27)

# 1. Esfuerzo (1 a 10) e impacto esperado (puntos de disponibilidad)
ideas = pd.DataFrame({
    "esfuerzo": [6, 2, 3, 7, 9, 8, 1, 4, 5, 2],
    "impacto": [4.5, 2.5, 3.0, 2.0, 3.5, 1.0, 0.8, 1.5, 4.0, 0.5]},
    index=["S1 preventivo", "S2 inspección", "S3 kanban", "S4 turno",
           "S5 telemetría", "S6 tercerizar", "rotular llantas",
           "capacitar conductores", "diagnóstico rápido",
           "limpiar bodega"])
cuad = np.where(ideas.esfuerzo <= 5,
                np.where(ideas.impacto >= 2, "hacerlo ya", "relleno"),
                np.where(ideas.impacto >= 2, "proyecto", "descartar"))
ideas["cuadrante"] = cuad
print(ideas.sort_values(["cuadrante", "impacto"],
                        ascending=[True, False]).to_string())

# 2. Sensibilidad: pesos al azar alrededor de los del AHP (Dirichlet)
w0 = np.array([0.47, 0.19, 0.07, 0.07, 0.19])
cal = pd.DataFrame({"S1 preventivo": [8, 4, 5, 7, 7],
                    "S2 inspección": [6, 9, 9, 6, 8],
                    "S3 kanban": [6, 7, 8, 7, 8],
                    "S1+S2+S3": [9, 5, 5, 7, 7]})
W = rng.dirichlet(w0 * 40, size=10000)         # 10 000 juegos de pesos
gana = cal.columns[np.argmax(W @ cal.values, axis=1)]
print("\n% de veces en primer lugar:")
print((pd.Series(gana).value_counts(normalize=True) * 100).round(1)
      .to_string())

# 3. Gráfico
fig, ax = plt.subplots(1, 2, figsize=(7, 2.9),
                       gridspec_kw={"width_ratios": [1.4, 1]})
a = ax[0]
a.axvline(5.5, color="0.5", lw=0.7, ls="--")
a.axhline(2, color="0.5", lw=0.7, ls="--")
for nom, r in ideas.iterrows():
    a.plot(r.esfuerzo, r.impacto, "o", ms=4, color="black")
    a.text(r.esfuerzo + 0.2, r.impacto + 0.08, nom.split()[0]
           if nom.startswith("S") else nom, fontsize=5.5)
for x, y, t in [(1, 4.8, "hacerlo ya"), (8, 4.8, "proyecto"),
                (1, 0.15, "relleno"), (8, 0.15, "descartar")]:
    a.text(x, y, t, fontsize=6.5, style="italic", color="0.35")
a.set_xlim(0, 11)
a.set_ylim(0, 5.2)
a.set_xlabel("esfuerzo (1 a 10)", fontsize=7)
a.set_ylabel("impacto (puntos de disponibilidad)", fontsize=7)
f = pd.Series(gana).value_counts(normalize=True) * 100
ax[1].barh(f.index, f.values, color="0.5", edgecolor="black", lw=0.5)
ax[1].invert_yaxis()
ax[1].set_xlabel("% de veces en primer lugar", fontsize=7)
for b in ax:
    b.tick_params(labelsize=6.5)
    b.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap27_esfuerzo_sensibilidad.png", dpi=300)
