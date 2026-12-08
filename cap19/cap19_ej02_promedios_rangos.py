"""Capítulo 19. Gage R&R por el método de promedios y rangos (X̄ y R),
siguiendo la hoja de recolección y el reporte de la plantilla del anexo G.
Usa los datos del estudio inicial del ejemplo 1 (cap19_gage_antes.csv).
Caso: fabricante de válvulas (metalmecánica)."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("cap19_gage_antes.csv")
df["um"] = (df["mm"] - 12) * 1000                  # lectura − 12 mm, en µm
X = df.pivot_table(index=["operador", "rep"], columns="pieza", values="um")
ops, n, r = ["A", "B", "C"], X.shape[1], 3
K1 = {2: 0.8862, 3: 0.5908}                         # según pruebas
K2 = {2: 0.7071, 3: 0.5231}                         # según evaluadores
K3 = {2: 0.7071, 3: 0.5231, 4: 0.4467, 5: 0.4030, 6: 0.3742,
      7: 0.3534, 8: 0.3375, 9: 0.3249, 10: 0.3146}  # según partes

# Hoja de recolección: promedio y rango de cada evaluador por parte
prom = {o: X.loc[o].mean() for o in ops}
rang = {o: X.loc[o].max() - X.loc[o].min() for o in ops}
prom_parte = X.mean()
R_bb = np.mean([rang[o].mean() for o in ops])       # R doble barra
X_dif = max(prom[o].mean() for o in ops) - min(prom[o].mean() for o in ops)
Rp = prom_parte.max() - prom_parte.min()
print("Lectura − 12.000 mm, en µm. Partes 1 a 10 y promedio de la fila")
for o in ops:
    for nom, fila in [(f"Prom. {o}", prom[o]), (f"Rango {o}", rang[o])]:
        print(f"{nom:<8}" + "".join(f"{v:6.1f}" for v in fila)
              + f"{fila.mean():7.2f}")
print(f"{'Parte':<8}" + "".join(f"{v:6.1f}" for v in prom_parte)
      + f"{prom_parte.mean():7.2f}")
print(f"R doble barra = {R_bb:.3f}; X dif = {X_dif:.3f}; Rp = {Rp:.3f}")

# Reporte: análisis de la unidad de medición
EV = R_bb * K1[r]
AV = np.sqrt(max((X_dif * K2[len(ops)]) ** 2 - EV ** 2 / (n * r), 0))
GRR = np.hypot(EV, AV)
PV = Rp * K3[n]
TV = np.hypot(GRR, PV)
for nom, v in [("EV", EV), ("AV", AV), ("GRR", GRR), ("PV", PV)]:
    print(f"{nom:<4}= {v:6.3f} µm   %{nom} = {100 * v / TV:5.1f} %   "
          f"%Tolerancia = {100 * 6 * v / 100:5.1f} %")
print(f"TV  = {TV:6.3f} µm   ndc = 1.41 × PV / GRR = "
      f"{1.41 * PV / GRR:.2f} → {int(1.41 * PV / GRR)}")

# Gráfico: cartas de promedios y de rangos por evaluador
A2, D4 = 1.023, 2.574                                # factores para r = 3
x_bb = prom_parte.mean()
fig, ax = plt.subplots(1, 2, figsize=(7, 2.8), sharex=False)
for i, o in enumerate(ops):
    xs = np.arange(n) + i * (n + 1)
    ax[0].plot(xs, prom[o], color="black", marker="o", ms=3, lw=0.8)
    ax[1].plot(xs, rang[o], color="black", marker="o", ms=3, lw=0.8)
    for a in ax:
        a.text(xs.mean(), 1.02, o, transform=a.get_xaxis_transform(),
               ha="center", fontsize=7)
for a, c, lim in [(ax[0], x_bb, [x_bb - A2 * R_bb, x_bb + A2 * R_bb]),
                  (ax[1], R_bb, [D4 * R_bb])]:
    a.axhline(c, color="black", lw=0.6)
    for v in lim:
        a.axhline(v, color="black", ls="--", lw=0.7)
        a.text(3 * n + 2.3, v, "LC", fontsize=6, va="bottom", ha="right")
    a.set_xticks([])
    a.tick_params(labelsize=7)
    a.spines[["top", "right"]].set_visible(False)
ax[0].set_title("(a) Promedios por parte y evaluador (µm)", fontsize=8,
                pad=12)
ax[1].set_title("(b) Rangos por parte y evaluador (µm)", fontsize=8,
                pad=12)
fig.tight_layout()
fig.savefig("cap19_promedios_rangos.png", dpi=300)
