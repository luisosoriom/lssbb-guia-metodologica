"""Capítulo 30. Optimización de dos respuestas con la función de
deseabilidad de Derringer y Suich (1980): adherencia (mayor es mejor)
y costo de energía por lote (menor es mejor). Caso: pintura en polvo."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import statsmodels.formula.api as smf

d = pd.read_csv("cap30_dcc.csv")
m = smf.ols("y ~ x1 + x2 + I(x1**2) + I(x2**2) + x1:x2", d).fit()


def costo(temp, tiempo):              # USD de gas por lote de piezas
    return 0.004 * (temp - 25) * tiempo


def d_mayor(y, L, T):                 # mayor es mejor
    return np.clip((y - L) / (T - L), 0, 1)


def d_menor(y, T, U):                 # menor es mejor
    return np.clip((U - y) / (U - T), 0, 1)


g = np.linspace(-np.sqrt(2), np.sqrt(2), 141)
x1, x2 = [v.ravel() for v in np.meshgrid(g, g)]
dentro = x1 ** 2 + x2 ** 2 <= 2.0     # región explorada por el DCC
r = pd.DataFrame({"x1": x1[dentro], "x2": x2[dentro]})
r["temp"], r["tiempo"] = 200 + 10 * r.x1, 20 + 5 * r.x2
r["adher"] = m.predict(r)
r["costo"] = costo(r.temp, r.tiempo)
r["d1"] = d_mayor(r.adher, 13.5, 14.5)
r["d2"] = d_menor(r.costo, 9.0, 16.0)
r["D"] = np.sqrt(r.d1 * r.d2)
o = r.loc[r.D.idxmax()]
print("Óptimo de deseabilidad:")
print(f"  {o.temp:.1f} °C y {o.tiempo:.1f} min")
print(f"  adherencia {o.adher:.2f} MPa (d1 = {o.d1:.3f})")
print(f"  costo {o.costo:.2f} USD por lote (d2 = {o.d2:.3f})")
print(f"  D = {o.D:.3f}")
s = r.loc[r.adher.idxmax()]
print("Máximo de adherencia, para comparar:")
print(f"  {s.temp:.1f} °C y {s.tiempo:.1f} min: {s.adher:.2f} MPa, "
      f"{s.costo:.2f} USD, D = {s.D:.3f}")
print(f"Ahorro por lote: {s.costo - o.costo:.2f} USD "
      f"({(s.costo - o.costo) / s.costo:.0%})")

piv = r.pivot_table(index="tiempo", columns="temp", values="D")
fig, ax = plt.subplots(figsize=(4.6, 3.4))
gris = LinearSegmentedColormap.from_list("gris", ["white", "0.55"])
im = ax.pcolormesh(piv.columns, piv.index, piv.values, cmap=gris,
                   shading="auto", vmin=0, vmax=1)
pa = r.pivot_table(index="tiempo", columns="temp", values="adher")
cs = ax.contour(pa.columns, pa.index, pa.values, levels=[13.5, 14.0],
                colors="black", linewidths=0.8, linestyles=["--", "-"])
ax.clabel(cs, fontsize=6, fmt="%.1f MPa")
pc = r.pivot_table(index="tiempo", columns="temp", values="costo")
cc = ax.contour(pc.columns, pc.index, pc.values, levels=[10, 12, 14],
                colors="black", linewidths=0.6, linestyles=":")
for t in ax.clabel(cc, fontsize=6, fmt="%d USD"):
    t.set_bbox(dict(fc="white", ec="none", pad=0.3))
ax.plot(o.temp, o.tiempo, "o", color="white", mec="black", ms=7)
ax.plot(s.temp, s.tiempo, "*", color="black", ms=10)
cb = fig.colorbar(im, ax=ax, shrink=0.85)
cb.set_label("deseabilidad D", fontsize=7)
cb.ax.tick_params(labelsize=6.5)
ax.set_xlabel("temperatura del horno (°C)", fontsize=7)
ax.set_ylabel("tiempo de curado (min)", fontsize=7)
ax.tick_params(labelsize=6.5)
fig.tight_layout()
fig.savefig("cap30_deseabilidad.png", dpi=300)
