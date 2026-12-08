"""Capítulo 32. Subgrupos racionales: la misma ensacadora de 8 boquillas
vista con dos formas de armar los subgrupos. La boquilla 5 llena
0.40 kg de más. Caso: cemento, sacos de 50 kg."""
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(322)
sesgo = np.zeros(8)
sesgo[4] = 0.40                               # boquilla 5 desajustada
horas = 24


def saco(boquilla, k=1):
    return 50.2 + sesgo[boquilla] + rng.normal(0, 0.25, k)


# Forma A: cada hora, un saco de cada boquilla (n = 8)
A = np.array([[saco(b)[0] for b in range(8)] for _ in range(horas)])
# Forma B: cada hora, 5 sacos seguidos de una boquilla, en rotación
bq = np.arange(horas) % 8
B = np.array([saco(b, 5) for b in bq])

const = {8: (0.373, 0.136, 1.864), 5: (0.577, 0.0, 2.114)}
res = {}
for nombre, x in (("A", A), ("B", B)):
    a2, d3, d4 = const[x.shape[1]]
    xb, r = x.mean(axis=1), np.ptp(x, axis=1)
    lc, rb = xb.mean(), r.mean()
    lic, lsc = lc - a2 * rb, lc + a2 * rb
    fuera = np.where((xb > lsc) | (xb < lic))[0] + 1
    res[nombre] = (xb, lc, lic, lsc)
    print(f"Forma {nombre}: n = {x.shape[1]}, R̄ = {rb:.3f}, límites "
          f"{lic:.3f} a {lsc:.3f}, ancho {lsc - lic:.3f} kg")
    print(f"   subgrupos fuera de control: {[int(j) for j in fuera]}")
print("Boquilla de los subgrupos fuera en B:",
      sorted({int(bq[j - 1]) + 1 for j in
              np.where((res['B'][0] > res['B'][3]))[0] + 1}))

fig, ax = plt.subplots(1, 2, figsize=(7, 2.6), sharey=True)
k = np.arange(1, horas + 1)
tit = {"A": "(a) un saco de cada boquilla",
       "B": "(b) 5 sacos de una boquilla"}
for a, nombre in zip(ax, ("A", "B")):
    xb, lc, lic, lsc = res[nombre]
    a.plot(k, xb, "o-", color="black", ms=3, lw=0.7, mfc="white")
    for v, est in ((lc, "-"), (lic, "--"), (lsc, "--")):
        a.axhline(v, color="0.3", ls=est, lw=0.8)
    if nombre == "B":
        m = bq == 4
        a.plot(k[m], xb[m], "s", color="black", ms=5,
               label="boquilla 5")
        a.legend(fontsize=6.5, frameon=False, loc="upper right")
    a.set_title(tit[nombre], fontsize=7.5)
    a.set_xlabel("hora", fontsize=7)
    a.tick_params(labelsize=6.5)
    a.spines[["top", "right"]].set_visible(False)
ax[0].set_ylabel("media del subgrupo (kg)", fontsize=7)
ax[0].set_ylim(49.88, 50.82)
fig.tight_layout()
fig.savefig("cap32_subgrupos.png", dpi=300)
