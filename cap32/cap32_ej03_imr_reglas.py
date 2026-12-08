"""Capítulo 32. Carta I-MR con reglas para causas especiales (Nelson,
1984). Caso: cemento, resistencia a la compresión a 2 días (MPa) de la
muestra compuesta diaria. Límites de los días 1 a 25; fase II después."""
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(3240)
y = rng.normal(24.0, 0.8, 45)
y[25:] -= 1.0                     # día 26: nuevo proveedor de yeso
y = y.round(1)
base = y[:25]
mr = np.abs(np.diff(base))
lc, mrb = base.mean(), mr.mean()
s = mrb / 1.128                                   # σ a corto plazo
lic, lsc = lc - 3 * s, lc + 3 * s
print(f"I:  LC = {lc:.2f}  LIC = {lic:.2f}  LSC = {lsc:.2f}  MPa")
print(f"MR: LC = {mrb:.2f}  LSC = {3.267 * mrb:.2f}  MPa")
print(f"σ con MR̄/d2 = {s:.2f}   σ con la desviación estándar = "
      f"{base.std(ddof=1):.2f}")

z = (y - lc) / s                                  # distancia en sigmas


def regla1(z, i):                                 # un punto fuera de 3σ
    return abs(z[i]) > 3


def regla2(z, i):                                 # 9 del mismo lado
    return i >= 8 and (np.all(z[i - 8:i + 1] > 0) or
                       np.all(z[i - 8:i + 1] < 0))


def regla3(z, i):                                 # 6 subiendo o bajando
    d = np.diff(z[max(0, i - 5):i + 1])
    return i >= 5 and (np.all(d > 0) or np.all(d < 0))


def regla5(z, i):                                 # 2 de 3 más allá de 2σ
    w = z[max(0, i - 2):i + 1]
    return i >= 2 and ((w > 2).sum() >= 2 or (w < -2).sum() >= 2)


reglas = {"1": regla1, "2": regla2, "3": regla3, "5": regla5}
senales = {}
for i in range(len(y)):
    for nom, f in reglas.items():
        if f(z, i):
            senales.setdefault(i + 1, []).append(nom)
fase1 = [dia for dia in senales if dia <= 25]
print("Señales en la fase I:", fase1 if fase1 else "ninguna")
for nom in reglas:
    dias = [dia for dia, rs in senales.items() if nom in rs and dia > 25]
    print(f"Regla {nom}: " + (f"primera señal el día {dias[0]}; "
          f"días con señal: {len(dias)}" if dias else "sin señal"))

fig, ax = plt.subplots(2, 1, figsize=(7, 4.2), sharex=True,
                       gridspec_kw=dict(height_ratios=[2, 1]))
d = np.arange(1, 46)
ax[0].plot(d, y, "o-", color="black", ms=3, lw=0.7, mfc="white")
for v, est in ((lc, "-"), (lic, "--"), (lsc, "--")):
    ax[0].axhline(v, color="0.3", ls=est, lw=0.8)
for k in (1, 2):
    for sg in (-1, 1):
        ax[0].axhline(lc + sg * k * s, color="0.75", lw=0.5, ls=":")
for dia in senales:
    ax[0].plot(dia, y[dia - 1], "s", color="black", ms=5)
ax[0].axvline(25.5, color="black", lw=0.8)
ax[0].text(13, lsc + 0.15, "fase I (límites)", ha="center", fontsize=6.5)
ax[0].text(35.5, lsc + 0.15, "fase II (vigilancia)", ha="center",
           fontsize=6.5)
ax[0].set_ylabel("resistencia (MPa)", fontsize=7)
mra = np.abs(np.diff(y))
ax[1].plot(d[1:], mra, "o-", color="black", ms=3, lw=0.7, mfc="white")
ax[1].axhline(mrb, color="0.3", lw=0.8)
ax[1].axhline(3.267 * mrb, color="0.3", ls="--", lw=0.8)
ax[1].set_ylabel("rango móvil", fontsize=7)
ax[1].set_xlabel("día", fontsize=7)
for a in ax:
    a.tick_params(labelsize=6.5)
    a.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap32_imr.png", dpi=300)
