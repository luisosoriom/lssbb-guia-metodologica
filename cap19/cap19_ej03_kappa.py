"""Capítulo 19. Análisis de acuerdo por atributos: 3 inspectores evalúan
2 veces 30 soldaduras (OK / NO) conocidas por un experto (estándar).
Kappa de Cohen contra el estándar y kappa de Fleiss entre todos.
Caso: fabricante de válvulas (metalmecánica)."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

rng = np.random.default_rng(1960)
estandar = np.array([1] * 18 + [0] * 12)          # 1 = OK, 0 = NO
limite = np.zeros(30, bool)
limite[[5, 11, 16, 19, 24, 28]] = True            # soldaduras dudosas
p_error = {"Insp. 1": 0.01, "Insp. 2": 0.03, "Insp. 3": 0.08}
filas = []
for insp, pe in p_error.items():
    for ensayo in (1, 2):
        pe_i = np.where(limite, 4 * pe, pe)
        cambio = rng.random(30) < pe_i
        if insp == "Insp. 3":                      # acepta de más
            cambio |= limite & (estandar == 0)
        filas += [(insp, ensayo, k, int(v)) for k, v in
                  enumerate(np.where(cambio, 1 - estandar, estandar))]
df = pd.DataFrame(filas, columns=["inspector", "ensayo", "pieza", "eval"])


def kappa_cohen(a, b):
    po = np.mean(a == b)
    pe = np.mean(a) * np.mean(b) + np.mean(1 - a) * np.mean(1 - b)
    return (po - pe) / (1 - pe)


def ic95(x, n):                                    # Clopper-Pearson
    return (stats.beta.ppf(.025, x, n - x + 1) if x > 0 else 0.0,
            stats.beta.ppf(.975, x + 1, n - x) if x < n else 1.0)


tabla = []
for insp, g in df.groupby("inspector"):
    e1 = g[g.ensayo == 1]["eval"].to_numpy()
    e2 = g[g.ensayo == 2]["eval"].to_numpy()
    dentro = int(np.sum(e1 == e2))
    vs_est = int(np.sum((e1 == estandar) & (e2 == estandar)))
    k = kappa_cohen(np.r_[e1, e2], np.r_[estandar, estandar])
    falsa_ac = int(np.sum(((e1 == 1) | (e2 == 1)) & (estandar == 0)))
    tabla.append((insp, dentro / 30, vs_est / 30, k, falsa_ac,
                  *ic95(vs_est, 30)))
tabla = pd.DataFrame(tabla, columns=["inspector", "%dentro", "%vs_est",
                                     "kappa_est", "acepta_NO", "li", "ls"])
# Kappa de Fleiss: 6 evaluaciones por pieza, categorías OK / NO
n_ok = df.groupby("pieza")["eval"].sum().to_numpy()
m = 6
pj = np.array([n_ok.sum(), (m - n_ok).sum()]) / (30 * m)
pi = (n_ok * (n_ok - 1) + (m - n_ok) * (m - n_ok - 1)) / (m * (m - 1))
k_fleiss = (pi.mean() - np.sum(pj ** 2)) / (1 - np.sum(pj ** 2))
print(tabla.drop(columns=["li", "ls"]).round(2).to_string(index=False))
print(f"Kappa de Fleiss entre todas las evaluaciones = {k_fleiss:.2f}")

# Gráfico: acuerdo contra el estándar con IC 95 % y kappa por inspector
fig, ax = plt.subplots(1, 2, figsize=(7, 2.8))
y = np.arange(3)
ax[0].errorbar(100 * tabla["%vs_est"], y,
               xerr=[100 * (tabla["%vs_est"] - tabla["li"]),
                     100 * (tabla["ls"] - tabla["%vs_est"])],
               fmt="s", color="black", ms=4, capsize=3, lw=0.8)
ax[0].set_yticks(y, tabla["inspector"])
ax[0].set_xlim(40, 100)
ax[0].set_ylim(-0.65, 2.5)
ax[0].set_xlabel("% de acuerdo con el estándar (IC 95 %)", fontsize=7)
ax[0].set_title("(a) Acuerdo de cada inspector", fontsize=8)
ax[1].barh(y, tabla["kappa_est"], 0.6, color=["0.75", "0.75", "0.35"],
           edgecolor="black", lw=0.5)
for v, t in [(0.75, "0.75"), (0.40, "0.40")]:
    ax[1].axvline(v, color="black", ls="--", lw=0.7)
    ax[1].text(v + 0.01, -0.55, t, fontsize=6.5)
ax[1].set_yticks(y, tabla["inspector"])
ax[1].set_xlim(0, 1)
ax[1].set_ylim(-0.65, 2.5)
ax[1].set_xlabel("kappa contra el estándar", fontsize=7)
ax[1].set_title("(b) Kappa de Cohen", fontsize=8)
for a in ax:
    a.tick_params(labelsize=7)
    a.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap19_kappa.png", dpi=300)
