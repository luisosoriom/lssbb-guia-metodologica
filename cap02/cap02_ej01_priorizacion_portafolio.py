"""Capítulo 2. Priorización con el índice de prioridad de Pareto (IPP)
y selección del portafolio con límites de presupuesto y Black Belts."""
from itertools import combinations
import pandas as pd
import matplotlib.pyplot as plt

# Proyectos candidatos de la distribuidora eléctrica (miles de dólares)
proyectos = pd.DataFrame({
    "proyecto": ["P1 Pérdidas no técnicas", "P2 Lectura de medidores",
                 "P3 Reclamos de facturación", "P4 Reconexión de servicio",
                 "P5 Inventario de transformadores", "P6 Cortes programados",
                 "P7 Cobranza de cartera", "P8 Atención en oficinas"],
    "ahorro": [900, 260, 420, 180, 350, 300, 640, 88],      # en 2 años
    "prob_exito": [0.60, 0.90, 0.85, 0.90, 0.80, 0.70, 0.75, 0.95],
    "costo": [150, 40, 60, 30, 90, 80, 110, 20],
    "meses": [9, 4, 5, 4, 6, 7, 6, 3],
    "black_belts": [2, 1, 1, 1, 1, 1, 1, 1],                # requeridos
})
p = proyectos
p["ipp"] = p.ahorro * p.prob_exito / (p.costo * p.meses)
p["beneficio_esperado"] = p.ahorro * p.prob_exito
p = p.sort_values("ipp", ascending=False).reset_index(drop=True)
print(p[["proyecto", "ipp", "beneficio_esperado", "costo"]].round(2)
      .to_string(index=False))

# Selección del portafolio: máximo beneficio esperado sin pasar los límites
PRESUPUESTO, BLACK_BELTS = 300, 4
mejor, mejor_valor = (), 0
for k in range(1, len(p) + 1):
    for combo in combinations(p.index, k):
        sub = p.loc[list(combo)]
        cabe = (sub.costo.sum() <= PRESUPUESTO
                and sub.black_belts.sum() <= BLACK_BELTS)
        if cabe:
            if sub.beneficio_esperado.sum() > mejor_valor:
                mejor, mejor_valor = combo, sub.beneficio_esperado.sum()
sel = p.loc[list(mejor)]
print(f"\nPortafolio: {', '.join(s.split()[0] for s in sel.proyecto)}")
print(f"Costo = {sel.costo.sum()} | Black Belts = {sel.black_belts.sum()}"
      f" | Beneficio esperado = {mejor_valor:,.0f}")

# Gráfico: IPP de cada proyecto, resaltando los seleccionados
fig, ax = plt.subplots(figsize=(7, 3.4))
colores = ["dimgray" if i in mejor else "lightgray" for i in p.index]
ax.barh(p.proyecto, p.ipp, color=colores, edgecolor="black", lw=0.6)
ax.invert_yaxis()
for i, v in enumerate(p.ipp):
    ax.text(v + 0.03, i, f"{v:.2f}", va="center", fontsize=8)
ax.set_xlabel("Índice de prioridad de Pareto (IPP)")
ax.set_title("Gris oscuro: proyectos del portafolio seleccionado",
             fontsize=9, loc="left")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap02_ipp_portafolio.png", dpi=300)
