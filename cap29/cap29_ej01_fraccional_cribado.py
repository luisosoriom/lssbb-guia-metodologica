"""Capítulo 29. Fraccional 2^(6-2) de resolución IV con 4 puntos
centrales: cribado de seis factores de la línea de pintura en polvo.
Respuesta: adherencia de la pintura (MPa). Efectos, estructura de alias,
método de Lenth, gráfico seminormal y prueba de curvatura."""
import itertools
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

rng = np.random.default_rng(29)
# Diseño base 2^4 en orden estándar; generadores E = ABC y F = BCD
d = pd.DataFrame([(a, b, c, dd) for dd, c, b, a in
                  itertools.product([-1, 1], repeat=4)],
                 columns=list("ABCD"))
d["E"] = d.A * d.B * d.C
d["F"] = d.B * d.C * d.D
mu = (13.0 + 0.80 * d.A + 0.60 * d.B + 0.45 * d.D + 0.40 * d.A * d.B
      - 0.70)                                   # curvatura: centro más alto
d["y"] = (mu + rng.normal(0, 0.25, 16)).round(2)
centros = (13.0 + rng.normal(0, 0.25, 4)).round(2)


def mult(*pal):                       # producto de "palabras": A·AB = B
    r = set()
    for p in pal:
        r ^= set(p)
    return "".join(sorted(r)) or "I"


gen = ["ABCE", "BCDF"]
rel = gen + [mult(*gen)]
print("Relación de definición: I = " + " = ".join(rel))
romano = {3: "III", 4: "IV", 5: "V"}
print("Resolución:", romano[min(len(p) for p in rel)])

# Efectos de las 15 columnas: 6 principales, 7 cadenas de dos factores
# y 2 cadenas de tres factores
cols = ["A", "B", "C", "D", "E", "F", "AB", "AC", "AD", "AE", "AF",
        "BD", "BF", "ABD", "ABF"]
filas = []
for c in cols:
    signo = np.prod([d[x] for x in c], axis=0)
    ef = d.y[signo == 1].mean() - d.y[signo == -1].mean()
    alias = sorted({mult(c, p) for p in rel} - {c},
                   key=lambda w: (len(w), w))
    corto = [a for a in alias if len(a) <= 2] or alias[:1]
    filas.append((c, ef, " = ".join([c] + corto)))
ef = pd.DataFrame(filas, columns=["col", "efecto", "cadena"])

# Método de Lenth
a = ef.efecto.abs()
s0 = 1.5 * a.median()
pse = 1.5 * a[a < 2.5 * s0].median()
me = stats.t.ppf(0.975, len(a) / 3) * pse
ef["activo"] = np.where(a > me, "sí", "")
print(f"PSE = {pse:.3f}   margen de error (ME) = {me:.3f}")
print(ef.reindex(a.sort_values(ascending=False).index)
      .round(3).to_string(index=False))

# Curvatura con los puntos centrales
yf, yc = d.y.mean(), centros.mean()
nf, nc = 16, 4
sc_curv = nf * nc * (yf - yc) ** 2 / (nf + nc)
cm_pe = centros.var(ddof=1)
F = sc_curv / cm_pe
print(f"Media factorial = {yf:.3f}   media de centros = {yc:.3f}")
print(f"SC curvatura = {sc_curv:.3f}   CM error puro = {cm_pe:.4f}  "
      f"(3 gl)")
print(f"F = {F:.1f}   valor p = {stats.f.sf(F, 1, nc - 1):.4f}")

# Gráfico seminormal (Daniel) con el ME de Lenth
o = ef.assign(abs=a).sort_values("abs").reset_index(drop=True)
q = stats.norm.ppf(0.5 + 0.5 * (np.arange(1, 16) - 0.5) / 15)
fig, ax = plt.subplots(1, 2, figsize=(7, 2.9))
ax[0].plot(o["abs"], q, "o", color="black", ms=4)
for i, r in o.iterrows():
    if r["abs"] > me:
        ax[0].annotate(r.cadena, (r["abs"], q[i]), xytext=(-6, 0),
                       textcoords="offset points", ha="right",
                       fontsize=6.5)
ax[0].axvline(me, color="black", ls="--", lw=0.8)
ax[0].text(me + 0.03, 0.15, f"ME = {me:.2f}", fontsize=6.5)
ax[0].set_xlabel("|efecto| (MPa)", fontsize=7)
ax[0].set_ylabel("cuantil seminormal", fontsize=7)
ax[0].set_title("(a) Gráfico seminormal de efectos", fontsize=7.5)
for f, ls, mk in (("A", "-", "o"), ("B", "--", "s"), ("D", ":", "^")):
    m = d.groupby(f).y.mean()
    ax[1].plot([-1, 1], m.values, ls=ls, marker=mk, color="black",
               ms=4, mfc="white", label=f)
ax[1].plot(0, yc, "*", color="black", ms=10, label="centros")
ax[1].set_xticks([-1, 0, 1], ["bajo", "centro", "alto"])
ax[1].set_ylabel("adherencia media (MPa)", fontsize=7)
ax[1].set_title("(b) Efectos principales y puntos centrales",
                fontsize=7.5)
ax[1].legend(fontsize=6.5, frameon=False, ncol=2, loc="lower right")
for x in ax:
    x.tick_params(labelsize=6.5)
    x.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap29_cribado.png", dpi=300)
d.assign(tipo="factorial").to_csv("cap29_cribado.csv", index=False)
pd.DataFrame({"y": centros}).to_csv("cap29_centros.csv", index=False)
