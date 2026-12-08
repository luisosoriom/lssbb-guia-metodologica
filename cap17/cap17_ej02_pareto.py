"""Capítulo 17. Diagrama de Pareto de las causas de demora en las
rotaciones del turno de la tarde, con porcentaje acumulado y línea del
80 %. Caso: tiempo de rotación de aeronaves en plataforma."""
import pandas as pd
import matplotlib.pyplot as plt

causas = pd.Series({"Combustible tardío": 46, "Carga de equipaje": 38,
                    "Limpieza de cabina": 21, "Abordaje": 15,
                    "Catering": 9, "Documentos de vuelo": 6, "Otras": 5})
causas = pd.concat([causas.drop("Otras").sort_values(ascending=False),
                    causas[["Otras"]]])     # "Otras" siempre al final
pct = 100 * causas / causas.sum()
acum = pct.cumsum()
print(pd.DataFrame({"demoras": causas, "%": pct.round(1),
                    "% acumulado": acum.round(1)}).to_string())

fig, ax = plt.subplots(figsize=(7, 3.4))
x = range(len(causas))
ax.bar(x, pct, color=["0.45" if a <= 80 or i == 0 else "0.85"
                      for i, a in enumerate(acum)],
       edgecolor="black", lw=0.6)
ax.plot(x, acum, color="black", marker="o", ms=4, lw=1)
for i, a in enumerate(acum):
    y = a - 9 if 70 < a < 80 else a + 3       # evita la línea del 80 %
    ax.text(i, y, f"{a:.0f} %", ha="center", fontsize=7)
ax.axhline(80, color="black", ls="--", lw=0.8)
ax.text(len(causas) - 0.6, 81.5, "80 %", fontsize=7, ha="right")
ax.set_xticks(list(x), causas.index, fontsize=7, rotation=20, ha="right")
ax.set_ylabel("% de las demoras", fontsize=8)
ax.set_ylim(0, 110)
ax.tick_params(axis="y", labelsize=7)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap17_pareto.png", dpi=300)
