"""Capítulo 30. Diseño central compuesto (DCC) rotable con 2 factores y
5 puntos centrales: ajuste del modelo de segundo orden, falta de ajuste,
punto estacionario y análisis canónico. Caso: pintura en polvo."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import statsmodels.formula.api as smf
from scipy import stats

a = np.sqrt(2)                       # alfa rotable: (2^2)^(1/4)
x1 = [-1, 1, -1, 1, -a, a, 0, 0, 0, 0, 0, 0, 0]
x2 = [-1, -1, 1, 1, 0, 0, -a, a, 0, 0, 0, 0, 0]
d = pd.DataFrame({"x1": x1, "x2": x2})
d["temp"] = 200 + 10 * d.x1          # °C
d["tiempo"] = 20 + 5 * d.x2          # min
rng = np.random.default_rng(301)
mu = (14.75 + 0.15 * d.x1 + 0.10 * d.x2 - 0.50 * d.x1 ** 2
      - 0.35 * d.x2 ** 2 - 0.20 * d.x1 * d.x2)
d["y"] = (mu + rng.normal(0, 0.12, 13)).round(2)
d.to_csv("cap30_dcc.csv", index=False, float_format="%.6f")

m = smf.ols("y ~ x1 + x2 + I(x1**2) + I(x2**2) + x1:x2", d).fit()
b = m.params
print("Coeficientes (unidades codificadas):")
print(b.round(4).to_string())
print(f"R2 = {m.rsquared:.4f}   R2 ajustado = {m.rsquared_adj:.4f}")

# Falta de ajuste: residuo = falta de ajuste + error puro (centros)
sc_res, gl_res = m.ssr, m.df_resid
c = d.y[(d.x1 == 0) & (d.x2 == 0)]
sc_pe, gl_pe = ((c - c.mean()) ** 2).sum(), len(c) - 1
sc_lof, gl_lof = sc_res - sc_pe, gl_res - gl_pe
F = (sc_lof / gl_lof) / (sc_pe / gl_pe)
print(f"SC regresión = {m.ess:.4f} (5 gl)   SC residuo = {sc_res:.4f} "
      f"({gl_res:.0f} gl)")
print(f"Falta de ajuste: SC = {sc_lof:.4f} ({gl_lof:.0f} gl)   "
      f"error puro: SC = {sc_pe:.4f} ({gl_pe} gl)")
print(f"F falta de ajuste = {F:.2f}   valor p = "
      f"{stats.f.sf(F, gl_lof, gl_pe):.3f}")

# Punto estacionario: xs = -1/2 B^-1 b
bl = np.array([b["x1"], b["x2"]])
B = np.array([[b["I(x1 ** 2)"], b["x1:x2"] / 2],
              [b["x1:x2"] / 2, b["I(x2 ** 2)"]]])
xs = -0.5 * np.linalg.solve(B, bl)
ys = b["Intercept"] + 0.5 * bl @ xs
lam = np.linalg.eigvalsh(B)
print(f"Punto estacionario codificado: x1 = {xs[0]:.3f}, "
      f"x2 = {xs[1]:.3f}")
print(f"En unidades reales: {200 + 10 * xs[0]:.1f} °C y "
      f"{20 + 5 * xs[1]:.1f} min;  adherencia predicha {ys:.2f} MPa")
print(f"Valores propios: {lam[0]:.4f} y {lam[1]:.4f}  ->  "
      + ("máximo" if lam.max() < 0 else
         "mínimo" if lam.min() > 0 else "silla"))

# Gráfico de contornos en unidades reales
g1, g2 = np.meshgrid(np.linspace(-1.6, 1.6, 120),
                     np.linspace(-1.6, 1.6, 120))
z = m.predict(pd.DataFrame({"x1": g1.ravel(), "x2": g2.ravel()}))
z = z.values.reshape(g1.shape)
fig, ax = plt.subplots(figsize=(4.6, 3.4))
cs = ax.contour(200 + 10 * g1, 20 + 5 * g2, z,
                levels=[13.0, 13.5, 14.0, 14.25, 14.5, 14.65],
                colors="black", linewidths=0.7)
ax.clabel(cs, fontsize=6, fmt="%.2f")
ax.plot(d.temp, d.tiempo, "o", color="0.4", ms=4, mfc="white")
ax.plot(200 + 10 * xs[0], 20 + 5 * xs[1], "*", color="black", ms=11)
ax.set_xlabel("temperatura del horno (°C)", fontsize=7)
ax.set_ylabel("tiempo de curado (min)", fontsize=7)
ax.tick_params(labelsize=6.5)
fig.tight_layout()
fig.savefig("cap30_contornos.png", dpi=300)
