"""Capítulo 19. Figura 19.1: exactitud y precisión con dianas. Figura 19.2:
estudios de sesgo, linealidad y estabilidad de un micrómetro con patrones.
Caso: fabricante de válvulas (metalmecánica)."""
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

rng = np.random.default_rng(1919)

# Figura 19.1: cuatro dianas
fig, ax = plt.subplots(1, 4, figsize=(7, 2.1))
casos = [("Exacto y preciso", 0, 0.12), ("Preciso, no exacto", 0.9, 0.12),
         ("Exacto, no preciso", 0, 0.55), ("Ni exacto ni preciso", 0.9,
                                           0.55)]
for a, (t, sesgo, sd) in zip(ax, casos):
    for r, g in [(2, "0.9"), (1.4, "0.75"), (0.8, "0.6"), (0.25, "0.3")]:
        a.add_patch(plt.Circle((0, 0), r, color=g, ec="black", lw=0.4))
    p = rng.normal([sesgo, sesgo * 0.6], sd, (10, 2))
    a.scatter(p[:, 0], p[:, 1], s=9, color="white", edgecolor="black",
              lw=0.6, zorder=3)
    a.set_xlim(-2.1, 2.1)
    a.set_ylim(-2.1, 2.1)
    a.set_aspect("equal")
    a.axis("off")
    a.set_title(t, fontsize=7.5)
fig.tight_layout()
fig.savefig("fig19_01_exactitud_precision.png", dpi=300)
plt.close(fig)

# Datos de los estudios de exactitud
ref = 12.000
sesgo_m = rng.normal(ref + 0.004, 0.003, 15)       # estudio de sesgo
patrones = np.array([10, 11, 12, 13, 14.0])        # estudio de linealidad
lin = [(x, x + 0.004 * (x - 10) / 2 - 0.002 + rng.normal(0, 0.0015))
       for x in patrones for _ in range(5)]
xr, yl = np.array(lin).T
sesgos = yl - xr
reg = stats.linregress(xr, sesgos)
estab = np.r_[rng.normal(ref, 0.002, 15), rng.normal(ref + 0.007, 0.002,
                                                       5)]
t_s = (sesgo_m.mean() - ref) / (sesgo_m.std(ddof=1) / np.sqrt(15))
p_s = 2 * stats.t.sf(abs(t_s), 14)
print(f"Sesgo: media = {sesgo_m.mean():.4f} mm, sesgo = "
      f"{sesgo_m.mean() - ref:+.4f} mm, t = {t_s:.2f}, p = {p_s:.4f}")
print(f"Linealidad: pendiente = {reg.slope:.5f}, p = {reg.pvalue:.4f}, "
      f"sesgo a 10 mm = {reg.intercept + reg.slope * 10:+.4f}, "
      f"a 14 mm = {reg.intercept + reg.slope * 14:+.4f}")

# Figura 19.2: sesgo, linealidad y estabilidad (desvíos en micrómetros)
um = 1000
fig, ax = plt.subplots(1, 3, figsize=(7, 2.4))
a = ax[0]
a.hist((sesgo_m - ref) * um, bins=7, color="0.8", edgecolor="black",
       lw=0.5)
a.axvline(0, color="black", ls="--", lw=0.8)
a.axvline((sesgo_m.mean() - ref) * um, color="black", lw=1.2)
a.set_ylim(0, 4.2)
a.text(-0.2, 3.7, "referencia", fontsize=6, ha="right")
a.text((sesgo_m.mean() - ref) * um + 0.2, 3.7, "promedio", fontsize=6)
a.set_title(f"(a) Sesgo = {(sesgo_m.mean() - ref) * um:+.1f} µm",
            fontsize=8)
a.set_xlabel("lectura − 12.000 mm (µm)", fontsize=7)
a = ax[1]
a.scatter(xr, sesgos * um, s=8, color="white", edgecolor="black", lw=0.5)
xx = np.linspace(9.8, 14.2, 10)
a.plot(xx, (reg.intercept + reg.slope * xx) * um, color="black", lw=1)
a.axhline(0, color="black", ls=":", lw=0.7)
a.set_title("(b) Linealidad: el sesgo cambia", fontsize=8)
a.set_xlabel("valor del patrón (mm)", fontsize=7)
a.set_ylabel("sesgo (µm)", fontsize=7)
a = ax[2]
lc = 3 * 2
d = (estab - ref) * um
a.plot(range(1, 21), d, color="black", marker="o", ms=3, lw=0.8)
for v, ls in [(0, "-"), (lc, "--"), (-lc, "--")]:
    a.axhline(v, color="black", ls=ls, lw=0.7)
a.scatter(np.arange(16, 21), d[15:], s=30, facecolor="none",
          edgecolor="black", lw=0.8)
a.text(1, lc + 0.6, "LSC", fontsize=6)
a.text(1, -lc - 1.8, "LIC", fontsize=6)
a.set_ylim(-8.5, 11)
a.set_title("(c) Estabilidad del patrón", fontsize=8)
a.set_xlabel("día", fontsize=7)
a.set_ylabel("lectura − 12.000 mm (µm)", fontsize=7)
for a in ax:
    a.tick_params(labelsize=6.5)
    a.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("fig19_02_sesgo_linealidad_estabilidad.png", dpi=300)
