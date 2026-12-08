"""Capítulo 5. Rendimiento a la primera (FTY), rendimiento acumulado (RTY)
y fábrica oculta. Caso: planta de envases plásticos, una semana."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

pasos = pd.DataFrame({
    "paso": ["Inyección", "Impresión", "Ensamble", "Empaque"],
    "entran": [10_000, 10_000, 10_000, 10_000],
    "sin_defecto": [9_490, 8_780, 9_690, 9_900],  # pasan sin reproceso
    "defectos": [520, 1_300, 310, 100],
})
pasos["fty"] = pasos.sin_defecto / pasos.entran
pasos["dpu"] = pasos.defectos / pasos.entran
rty = pasos.fty.prod()
dpu_total = pasos.dpu.sum()
rendimiento_final = 9_700 / 10_000   # buenas al final, tras reprocesos

print(pasos[["paso", "fty", "dpu"]].round(3).to_string(index=False))
print(f"\nRTY = {rty:.3f}")
print(f"RTY estimado con e^(-DPU) = {np.exp(-dpu_total):.3f}")
print(f"Rendimiento final reportado = {rendimiento_final:.3f}")
print(f"Fábrica oculta = {rendimiento_final - rty:.3f} "
      f"({(rendimiento_final - rty) * 10_000:,.0f} unidades reprocesadas)")

# Gráfico: FTY por paso, RTY y rendimiento final
fig, ax = plt.subplots(figsize=(7, 3.4))
etiquetas = list(pasos.paso) + ["RTY"]
valores = list(pasos.fty) + [rty]
colores = ["lightgray"] * len(pasos) + ["dimgray"]
ax.bar(etiquetas, valores, color=colores, edgecolor="black", lw=0.6)
for i, v in enumerate(valores):
    ax.text(i, v + 0.005, f"{v:.3f}", ha="center", fontsize=8)
ax.axhline(rendimiento_final, color="black", ls="--", lw=1)
ax.text(4.45, rendimiento_final + 0.005,
        "Rendimiento final\nreportado: 0.970",
        fontsize=7.5, ha="right", va="bottom")
ax.annotate("", xy=(4, rty + 0.013), xytext=(4, rendimiento_final),
            arrowprops=dict(arrowstyle="<->", lw=1))
ax.text(4.25, (rty + rendimiento_final) / 2 - 0.01, "fábrica\noculta",
        fontsize=7.5)
ax.set_ylim(0.75, 1.0)
ax.set_ylabel("Rendimiento")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap05_rty.png", dpi=300)
