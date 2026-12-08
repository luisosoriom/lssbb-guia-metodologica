"""Capítulo 32. Carta X̄-R en fase I: límites de prueba, causa especial,
recálculo y límites para la fase II. Caso: cemento, peso de sacos de
50 kg, subgrupos de 5 sacos consecutivos de la misma boquilla."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

A2, D3, D4, d2 = 0.577, 0.0, 2.114, 2.326        # constantes para n = 5
rng = np.random.default_rng(32)
x = rng.normal(50.20, 0.25, (25, 5))
x[16] += 0.55                     # subgrupo 17: balanza mal ajustada
x = x.round(2)
pd.DataFrame(x, index=range(1, 26)).to_csv("cap32_sacos.csv")
xb, r = x.mean(axis=1), x.max(axis=1) - x.min(axis=1)


def limites(xb, r):
    xbb, rb = xb.mean(), r.mean()
    return xbb, xbb - A2 * rb, xbb + A2 * rb, rb, D3 * rb, D4 * rb


xbb, lic, lsc, rb, licr, lscr = limites(xb, r)
print(f"Prueba, medias:  LC = {xbb:.3f}  LIC = {lic:.3f}  LSC = {lsc:.3f}")
print(f"        rangos:  LC = {rb:.3f}  LIC = {licr:.3f}  LSC = {lscr:.3f}")
fuera = np.where((xb > lsc) | (xb < lic) | (r > lscr))[0] + 1
print("Subgrupos fuera de control:", [int(j) for j in fuera])

ok = np.ones(25, bool)
ok[fuera - 1] = False                       # causa encontrada y corregida
xbb2, lic2, lsc2, rb2, licr2, lscr2 = limites(xb[ok], r[ok])
print(f"Fase II, medias: LC = {xbb2:.3f}  LIC = {lic2:.3f}  LSC = {lsc2:.3f}")
print(f"        rangos:  LC = {rb2:.3f}  LIC = {licr2:.3f}  "
      f"LSC = {lscr2:.3f}")
print(f"σ dentro = R̄ / d2 = {rb2 / d2:.3f} kg")

fig, ax = plt.subplots(2, 1, figsize=(7, 4.2), sharex=True)
k = np.arange(1, 26)
for a, y, c, li, ls, t in [(ax[0], xb, xbb2, lic2, lsc2, "media (kg)"),
                           (ax[1], r, rb2, licr2, lscr2, "rango (kg)")]:
    a.plot(k, y, "o-", color="black", ms=3.5, lw=0.8, mfc="white")
    for v, est in ((c, "-"), (li, "--"), (ls, "--")):
        a.hlines(v, 0.5, 25.5, color="0.3", ls=est, lw=0.8)
    a.text(25.6, ls, f"LSC {ls:.2f}", va="center", fontsize=6.5)
    a.text(25.6, li, f"LIC {li:.2f}", va="center", fontsize=6.5)
    a.set_ylabel(t, fontsize=7)
    a.tick_params(labelsize=6.5)
    a.spines[["top", "right"]].set_visible(False)
for j in fuera:
    ax[0].plot(j, xb[j - 1], "s", color="black", ms=6)
    ax[0].annotate("causa especial", (j, xb[j - 1]), (j + 1.2, xb[j - 1]),
                   fontsize=6.5, va="center")
ax[1].set_xlabel("subgrupo (una hora)", fontsize=7)
ax[1].set_xlim(0.5, 28)
fig.tight_layout()
fig.savefig("cap32_xbarra_r.png", dpi=300)
