"""Capítulo 20. Capacidad de un proceso normal: peso neto de llenado de un
frasco de crema (50 ± 1.5 g), 25 subgrupos de 5 frascos. Verifica control y
normalidad, y calcula Cp, Cpk, Pp, Ppk, Cpm, ppm y el desplazamiento real.
Caso: fabricante de cosméticos."""
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

rng = np.random.default_rng(11)
lie, lse, meta, n = 48.5, 51.5, 50.0, 5
medias = 50.35 + rng.normal(0, 0.12, 25)           # deriva entre turnos
datos = np.array([rng.normal(m, 0.32, n) for m in medias]).round(2)

# 1. Control: carta X̄-R (d2 = 2.326, A2 = 0.577, D4 = 2.114 para n = 5)
xb, R = datos.mean(axis=1), np.ptp(datos, axis=1)
x_bb, R_b = xb.mean(), R.mean()
fuera = np.sum(abs(xb - x_bb) > 0.577 * R_b) + np.sum(R > 2.114 * R_b)
# 2. Normalidad de los 125 datos
p_norm = stats.shapiro(datos.ravel()).pvalue
# 3. Índices de corto plazo (σ dentro) y de largo plazo (σ total)
s_dentro = R_b / 2.326
s_total = datos.std(ddof=1)
mu = datos.mean()


def indices(s):
    cp = (lse - lie) / (6 * s)
    cpk = min(lse - mu, mu - lie) / (3 * s)
    ppm = 1e6 * (stats.norm.cdf(lie, mu, s) + stats.norm.sf(lse, mu, s))
    return cp, cpk, ppm, stats.norm.isf(ppm / 1e6)  # Z de referencia


cp, cpk, ppm_c, z_c = indices(s_dentro)
pp, ppk, ppm_l, z_l = indices(s_total)
cpm = (lse - lie) / (6 * np.sqrt(s_total ** 2 + (mu - meta) ** 2))
print(f"Puntos fuera de control: {fuera}   Shapiro-Wilk p = {p_norm:.2f}")
print(f"Media = {mu:.3f} g   σ dentro = {s_dentro:.3f}   "
      f"σ total = {s_total:.3f}")
print(f"Corto plazo: Cp = {cp:.2f}  Cpk = {cpk:.2f}  ppm = {ppm_c:7.0f}"
      f"  Z = {z_c:.2f}")
print(f"Largo plazo: Pp = {pp:.2f}  Ppk = {ppk:.2f}  ppm = {ppm_l:7.0f}"
      f"  Z = {z_l:.2f}")
print(f"Cpm = {cpm:.2f}   Desplazamiento real Z corto − Z largo = "
      f"{z_c - z_l:.2f}")

# Gráfico: histograma con especificaciones y curvas de corto y largo plazo
fig, ax = plt.subplots(1, 2, figsize=(7, 2.9),
                       gridspec_kw={"width_ratios": [1.5, 1]})
a = ax[0]
a.hist(datos.ravel(), bins=18, density=True, color="0.85",
       edgecolor="black", lw=0.5)
x = np.linspace(48, 54.5, 400)
a.plot(x, stats.norm.pdf(x, mu, s_dentro), color="black", lw=1,
       label=f"corto plazo (Cpk = {cpk:.2f})")
a.plot(x, stats.norm.pdf(x, mu, s_total), color="black", ls="--", lw=1,
       label=f"largo plazo (Ppk = {ppk:.2f})")
for v, t in [(lie, "LIE"), (meta, "meta"), (lse, "LSE")]:
    a.axvline(v, color="black", ls=":" if t == "meta" else "-", lw=0.8)
    a.text(v, 1.02, t, ha="center", fontsize=7,
           transform=a.get_xaxis_transform())
a.legend(fontsize=6.5, frameon=False, loc="upper right")
a.set_yticks([])
a.set_xlabel("peso neto (g)", fontsize=7)
a = ax[1]
a.plot(range(1, 26), xb, color="black", marker="o", ms=3, lw=0.8)
for v, ls in [(x_bb, "-"), (x_bb + 0.577 * R_b, "--"),
              (x_bb - 0.577 * R_b, "--")]:
    a.axhline(v, color="black", ls=ls, lw=0.7)
a.axhline(meta, color="black", ls=":", lw=0.7)
a.set_title("Carta X̄ de los 25 subgrupos", fontsize=8)
a.set_xlabel("subgrupo", fontsize=7)
for a in ax:
    a.tick_params(labelsize=7)
    a.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap20_capacidad_normal.png", dpi=300)
