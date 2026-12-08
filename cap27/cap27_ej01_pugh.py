"""Capítulo 27. Matriz de Pugh: seis soluciones candidatas comparadas
contra la referencia (el taller actual, solo correctivo) en seis
criterios, con +, S (igual) y −. Caso: transporte urbano de buses."""
import pandas as pd
import matplotlib.pyplot as plt

criterios = ["disponibilidad de buses", "costo", "tiempo para implantar",
             "riesgo de la implantación", "aceptación del personal",
             "facilidad de sostener"]
sol = {"S1 preventivo por km": "+ - S S + +",
       "S2 inspección de salida": "+ + + + S +",
       "S3 kanban de repuestos": "+ S + + S +",
       "S4 segundo turno de taller": "+ - S S - S",
       "S5 telemetría": "+ - - - S S",
       "S6 tercerizar el taller": "S - - - - -"}
m = pd.DataFrame({k: v.split() for k, v in sol.items()}, index=criterios)
res = pd.DataFrame({"+": (m == "+").sum(), "−": (m == "-").sum(),
                    "S": (m == "S").sum()})
res["neto"] = res["+"] - res["−"]
print(m.rename(columns=lambda c: c[:2]).to_string())
print()
print(res.sort_values("neto", ascending=False).to_string())

# Gráfico: la matriz con sus símbolos y el puntaje neto
fig, ax = plt.subplots(figsize=(7, 3.1))
val = m.replace({"+": 1, "S": 0, "-": -1}).astype(int).values
ax.imshow(val, cmap="Greys", vmin=-1.6, vmax=1.6, aspect="auto")
for i in range(val.shape[0]):
    for j in range(val.shape[1]):
        s = {"+": "+", "S": "S", "-": "−"}[m.iat[i, j]]
        ax.text(j, i, s, ha="center", va="center", fontsize=9,
                color="white" if val[i, j] == 1 else "black")
ax.set_xticks(range(6), [f"{k.split()[0]}\nneto {res.neto[k]:+d}"
                         for k in m.columns], fontsize=6.5)
ax.set_yticks(range(6), criterios, fontsize=6.5)
ax.xaxis.tick_top()
ax.set_title("referencia: taller actual (solo correctivo)", fontsize=6.5,
             y=-0.12)
fig.tight_layout()
fig.savefig("cap27_pugh.png", dpi=300)
