"""Capítulo 20. Capacidad de un proceso no normal: horas desde el pedido
hasta el despacho a distribuidores, con límite superior de 48 h. Compara el
supuesto normal, el ajuste lognormal (método de percentiles) y la
transformación de Box-Cox. Caso: fabricante de cosméticos."""
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

rng = np.random.default_rng(48)
horas = rng.lognormal(np.log(16), 0.48, 150).round(1)
lse = 48.0
obs = np.mean(horas > lse)
p_norm = stats.shapiro(horas).pvalue

# 1. Supuesto normal (incorrecto para datos asimétricos)
m, s = horas.mean(), horas.std(ddof=1)
ppk_n = (lse - m) / (3 * s)
ppm_n = 1e6 * stats.norm.sf(lse, m, s)
# 2. Lognormal y método de percentiles:
#    Ppu = (LSE − mediana) / (percentil 99.865 − mediana)
forma, _, escala = stats.lognorm.fit(horas, floc=0)
md = stats.lognorm.median(forma, 0, escala)
x_sup = stats.lognorm.ppf(0.99865, forma, 0, escala)
ppk_l = (lse - md) / (x_sup - md)
ppm_l = 1e6 * stats.lognorm.sf(lse, forma, 0, escala)
# 3. Box-Cox: se transforman los datos y el límite con el mismo λ
y, lam = stats.boxcox(horas)
lse_t = (lse ** lam - 1) / lam
ppk_t = (lse_t - y.mean()) / (3 * y.std(ddof=1))
ppm_t = 1e6 * stats.norm.sf(lse_t, y.mean(), y.std(ddof=1))
print(f"n = {horas.size}  media = {m:.1f} h  mediana = {np.median(horas):.1f}"
      f" h  Shapiro-Wilk p = {p_norm:.4f}")
print(f"Observado fuera del límite: {obs:.2%} ({1e6 * obs:.0f} ppm)")
print(f"{'Método':<24}{'Ppk':>6}{'ppm esperadas':>16}")
for nom, k, ppm in [("Normal (no aplica)", ppk_n, ppm_n),
                    ("Lognormal, percentiles", ppk_l, ppm_l),
                    (f"Box-Cox (λ = {lam:.2f})", ppk_t, ppm_t)]:
    print(f"{nom:<24}{k:6.2f}{ppm:16.0f}")

# Gráfico: datos con los dos modelos y datos transformados
fig, ax = plt.subplots(1, 2, figsize=(7, 2.8))
a = ax[0]
a.hist(horas, bins=25, density=True, color="0.85", edgecolor="black",
       lw=0.5)
x = np.linspace(0.1, 70, 400)
a.plot(x, stats.norm.pdf(x, m, s), color="black", ls=":", lw=1.2,
       label=f"normal (Ppk = {ppk_n:.2f})")
a.plot(x, stats.lognorm.pdf(x, forma, 0, escala), color="black", lw=1.2,
       label=f"lognormal (Ppk = {ppk_l:.2f})")
a.axvline(lse, ymax=0.62, color="black", lw=0.9)
a.text(lse + 1, 0.45, "LSE = 48 h", fontsize=7,
       transform=a.get_xaxis_transform())
a.legend(fontsize=6.5, frameon=False)
a.set_yticks([])
a.set_xlabel("horas hasta el despacho", fontsize=7)
a.set_title("(a) Datos originales", fontsize=8)
a = ax[1]
a.hist(y, bins=20, density=True, color="0.85", edgecolor="black", lw=0.5)
xt = np.linspace(y.min() - 0.5, lse_t + 0.5, 300)
a.plot(xt, stats.norm.pdf(xt, y.mean(), y.std(ddof=1)), color="black",
       lw=1.2)
a.axvline(lse_t, color="black", lw=0.9)
a.text(lse_t, 1.02, "LSE transformado", fontsize=7, ha="center",
       transform=a.get_xaxis_transform())
a.set_yticks([])
a.set_xlabel(f"(horas^λ − 1) / λ, con λ = {lam:.2f}", fontsize=7)
a.set_title("(b) Datos transformados con Box-Cox", fontsize=8, pad=12)
for a in ax:
    a.tick_params(labelsize=7)
    a.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap20_capacidad_no_normal.png", dpi=300)
