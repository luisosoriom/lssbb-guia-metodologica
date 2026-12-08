"""Capítulo 38. Fase de medir: línea base de la merma de cerveza en la
línea de latas y Pareto de sus fuentes. Caso: cervecería, línea 3."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

rng = np.random.default_rng(66)
merma = rng.normal(2.80, 0.35, 60).round(2)    # % del volumen, 60 días
hl_anio, costo_hl = 620_000, 60                 # volumen y costo (USD/hl)
print(f"Merma diaria: media {merma.mean():.2f} %, s {merma.std(ddof=1):.2f}"
      f", mín {merma.min():.2f}, máx {merma.max():.2f}")
perdida = hl_anio * merma.mean() / 100
print(f"Pérdida anual: {perdida:,.0f} hl = "
      f"{perdida * costo_hl:,.0f} USD".replace(",", " "))

fuentes = pd.Series({"Espuma en el llenado": 593,
                     "Rechazo por bajo nivel": 319,
                     "Arranques y cambios": 261,
                     "Latas dañadas": 159, "Otras": 116})   # hl al mes
pct = 100 * fuentes / fuentes.sum()
acum = pct.cumsum()
for f, v in fuentes.items():
    print(f"  {f:<24} {v:4d} hl  {pct[f]:5.1f} %  acum. {acum[f]:5.1f} %")

fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.2, 2.8),
                             gridspec_kw={"width_ratios": [1.2, 1]})
a1.plot(np.arange(1, 61), merma, "o-", color="black", ms=2.5, lw=0.7)
a1.axhline(merma.mean(), color="0.4", ls="--", lw=0.8)
a1.text(62, merma.mean(), f"{merma.mean():.2f} %", fontsize=6.5,
        va="center")
a1.set_xlim(0, 70)
a1.set_xlabel("día", fontsize=7)
a1.set_ylabel("merma (%)", fontsize=7)
a1.set_title("(a) línea base de la merma", fontsize=7.5)
x = np.arange(len(fuentes))
a2.bar(x, fuentes.values, color="0.6", edgecolor="black", lw=0.5)
b = a2.twinx()
b.plot(x, acum.values, "o-", color="black", ms=3, lw=0.9)
b.set_ylim(0, 105)
b.set_ylabel("% acumulado", fontsize=7)
a2.set_xticks(x)
a2.set_xticklabels(["Espuma", "Bajo\nnivel", "Arranques", "Latas\ndañadas",
                    "Otras"], fontsize=6)
a2.set_ylabel("hl al mes", fontsize=7)
a2.set_title("(b) Pareto de las fuentes", fontsize=7.5)
for a in (a1, a2, b):
    a.tick_params(labelsize=6.5)
    a.spines["top"].set_visible(False)
a1.spines["right"].set_visible(False)
fig.tight_layout()
fig.savefig("cap38_linea_base.png", dpi=300)
